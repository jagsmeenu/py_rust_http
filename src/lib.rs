use pyo3::prelude::*;
use pyo3::types::{PyList, PyListMethods};
use reqwest::Client;
use serde_json::Value;
use std::collections::HashMap;
use std::time::{Duration, Instant};
use tokio::runtime::Runtime;
use prometheus::{
    register_histogram_vec, register_counter_vec, register_gauge,
    HistogramVec, CounterVec, Gauge, TextEncoder, Encoder,
};
use lazy_static::lazy_static;

lazy_static! {
    static ref REQUEST_DURATION: HistogramVec = register_histogram_vec!(
        "http_request_duration_seconds",
        "HTTP request duration in seconds",
        &["method", "status"]
    ).unwrap();
    
    static ref REQUEST_COUNT: CounterVec = register_counter_vec!(
        "http_request_total",
        "Total HTTP requests",
        &["method", "status"]
    ).unwrap();
    
    static ref BATCH_DURATION: HistogramVec = register_histogram_vec!(
        "batch_request_duration_seconds",
        "Batch request duration in seconds",
        &["method"]
    ).unwrap();
    
    static ref BATCH_SIZE: Gauge = register_gauge!(
        "batch_request_size",
        "Number of requests in batch"
    ).unwrap();
    
    static ref SERIALIZATION_DURATION: HistogramVec = register_histogram_vec!(
        "serialization_duration_seconds",
        "JSON serialization duration in seconds",
        &["operation"]
    ).unwrap();
    
    static ref ACTIVE_REQUESTS: Gauge = register_gauge!(
        "active_requests",
        "Number of active requests"
    ).unwrap();
}

#[derive(Clone)]
pub struct RequestMetrics {
    pub duration_ms: f64,
    pub status_code: u16,
    pub serialization_ms: f64,
    pub deserialization_ms: f64,
}

#[pyclass]
#[derive(Clone)]
pub struct HttpClient {
    client: Client,
    timeout: Duration,
}

#[pymethods]
impl HttpClient {
    #[new]
    #[pyo3(signature = (timeout_secs=30, max_connections=100))]
    fn new(timeout_secs: u64, max_connections: usize) -> PyResult<Self> {
        if timeout_secs == 0 {
            return Err(PyErr::new::<pyo3::exceptions::PyValueError, _>(
                "timeout_secs must be greater than 0"
            ));
        }
        if max_connections == 0 {
            return Err(PyErr::new::<pyo3::exceptions::PyValueError, _>(
                "max_connections must be greater than 0"
            ));
        }

        let client = Client::builder()
            .timeout(Duration::from_secs(timeout_secs))
            .pool_max_idle_per_host(max_connections)
            .pool_idle_timeout(Duration::from_secs(90))
            .tcp_keepalive(Duration::from_secs(60))
            .http2_adaptive_window(true)
            .build()
            .map_err(|e| PyErr::new::<pyo3::exceptions::PyRuntimeError, _>(e.to_string()))?;

        Ok(HttpClient {
            client,
            timeout: Duration::from_secs(timeout_secs),
        })
    }

    #[pyo3(signature = (endpoint, method, requests))]
    fn execute_requests(
        &self,
        endpoint: String,
        method: String,
        requests: &Bound<'_, PyList>,
    ) -> PyResult<(Vec<String>, HashMap<String, f64>)> {
        // Validate inputs
        if endpoint.is_empty() {
            return Err(PyErr::new::<pyo3::exceptions::PyValueError, _>(
                "endpoint cannot be empty"
            ));
        }
        if requests.len() == 0 {
            return Err(PyErr::new::<pyo3::exceptions::PyValueError, _>(
                "requests list cannot be empty"
            ));
        }

        let batch_start = Instant::now();
        let rt = Runtime::new()
            .map_err(|e| PyErr::new::<pyo3::exceptions::PyRuntimeError, _>(e.to_string()))?;

        let method_upper = method.to_uppercase();
        
        // Validate HTTP method
        if method_upper != "GET" && method_upper != "POST" {
            return Err(PyErr::new::<pyo3::exceptions::PyValueError, _>(
                format!("Unsupported HTTP method: {}. Only GET and POST are supported", method)
            ));
        }
        let mut tasks = Vec::new();

        // Parse requests from Python
        let parse_start = Instant::now();
        for item in requests.iter() {
            let tuple = item.downcast::<pyo3::types::PyTuple>()?;
            
            let payload_str: String = tuple.get_item(0)?.extract()?;
            let query_params_item = tuple.get_item(1)?;
            let query_params_dict = query_params_item.downcast::<pyo3::types::PyDict>()?;
            
            let mut query_params = HashMap::new();
            for (key, value) in query_params_dict.iter() {
                let k: String = key.extract()?;
                let v: String = value.extract()?;
                query_params.insert(k, v);
            }

            let ser_start = Instant::now();
            let payload: Option<Value> = if payload_str.is_empty() {
                None
            } else {
                Some(serde_json::from_str(&payload_str)
                    .map_err(|e| PyErr::new::<pyo3::exceptions::PyValueError, _>(
                        format!("Invalid JSON payload: {}", e)
                    ))?)
            };
            let ser_duration = ser_start.elapsed().as_secs_f64();
            SERIALIZATION_DURATION.with_label_values(&["request"]).observe(ser_duration);

            tasks.push((payload, query_params));
        }
        let parse_duration = parse_start.elapsed().as_secs_f64() * 1000.0;

        BATCH_SIZE.set(tasks.len() as f64);
        ACTIVE_REQUESTS.set(tasks.len() as f64);

        // Execute requests in parallel
        let exec_start = Instant::now();
        let results = rt.block_on(async {
            let futures: Vec<_> = tasks
                .into_iter()
                .map(|(payload, query_params)| {
                    let client = self.client.clone();
                    let endpoint = endpoint.clone();
                    let method = method_upper.clone();

                    async move {
                        execute_single_request(client, endpoint, method, payload, query_params).await
                    }
                })
                .collect();

            futures::future::join_all(futures).await
        });
        let exec_duration = exec_start.elapsed().as_secs_f64() * 1000.0;
        
        ACTIVE_REQUESTS.set(0.0);

        // Process results and collect metrics
        let deser_start = Instant::now();
        let processed_results: Result<Vec<String>, _> = results
            .into_iter()
            .map(|r| {
                r.map_err(|e| PyErr::new::<pyo3::exceptions::PyRuntimeError, _>(e.to_string()))
            })
            .collect();
        let deser_duration = deser_start.elapsed().as_secs_f64() * 1000.0;
        SERIALIZATION_DURATION.with_label_values(&["response"]).observe(deser_duration / 1000.0);

        let total_duration = batch_start.elapsed().as_secs_f64();
        BATCH_DURATION.with_label_values(&[&method_upper]).observe(total_duration);

        // Collect timing metrics
        let mut metrics = HashMap::new();
        metrics.insert("total_duration_ms".to_string(), total_duration * 1000.0);
        metrics.insert("parse_duration_ms".to_string(), parse_duration);
        metrics.insert("execution_duration_ms".to_string(), exec_duration);
        metrics.insert("deserialization_duration_ms".to_string(), deser_duration);
        metrics.insert("request_count".to_string(), BATCH_SIZE.get());

        Ok((processed_results?, metrics))
    }

    /// Get current metrics in Prometheus text format
    fn get_metrics(&self) -> PyResult<String> {
        let encoder = TextEncoder::new();
        let metric_families = prometheus::gather();
        let mut buffer = Vec::new();
        encoder.encode(&metric_families, &mut buffer)
            .map_err(|e| PyErr::new::<pyo3::exceptions::PyRuntimeError, _>(e.to_string()))?;
        
        String::from_utf8(buffer)
            .map_err(|e| PyErr::new::<pyo3::exceptions::PyRuntimeError, _>(e.to_string()))
    }
}

async fn execute_single_request(
    client: Client,
    endpoint: String,
    method: String,
    payload: Option<Value>,
    query_params: HashMap<String, String>,
) -> Result<String, Box<dyn std::error::Error + Send + Sync>> {
    let start = Instant::now();
    
    let mut request_builder = match method.as_str() {
        "GET" => client.get(&endpoint),
        "POST" => client.post(&endpoint),
        _ => return Err(format!("Unsupported HTTP method: {}", method).into()),
    };

    // Add query parameters
    for (key, value) in query_params {
        request_builder = request_builder.query(&[(key, value)]);
    }

    // Add JSON payload for POST
    if method == "POST" {
        if let Some(json_payload) = payload {
            request_builder = request_builder.json(&json_payload);
        }
    }

    let response = request_builder.send().await?;
    let status = response.status();
    let _status_code = status.as_u16();
    let body = response.text().await?;

    let duration = start.elapsed().as_secs_f64();
    
    // Record metrics
    let status_label = if status.is_success() { "success" } else { "error" };
    REQUEST_DURATION.with_label_values(&[&method, status_label]).observe(duration);
    REQUEST_COUNT.with_label_values(&[&method, status_label]).inc();

    if status.is_success() {
        Ok(body)
    } else {
        Err(format!("HTTP {}: {}", status, body).into())
    }
}

#[pymodule]
fn rust_http_parallel(m: &Bound<'_, PyModule>) -> PyResult<()> {
    m.add_class::<HttpClient>()?;
    Ok(())
}
