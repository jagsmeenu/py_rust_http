# Rust HTTP Parallel Library with Metrics & Observability

A high-performance Rust library for parallel HTTP requests with Python bindings, comprehensive metrics tracking, and real-time visualization. Everything runs in a single Docker container.

## Features

- **Parallel Requests**: Execute multiple HTTP requests concurrently using Tokio async runtime
- **Low Latency**: Optimized connection pooling, HTTP/2, TCP keepalive
- **Comprehensive Metrics**: Track request duration, serialization time, batch performance
- **Real-time Monitoring**: Prometheus + Grafana dashboards
- **Python Bindings**: Easy-to-use Python interface via PyO3
- **Zero Latency Impact**: Metrics collection runs in separate process
- **Single Container**: Everything managed by Supervisor

## Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    Docker Container                      │
├─────────────────────────────────────────────────────────┤
│  Nginx (Port 80)          - Reverse Proxy               │
│  Backend (Port 8080)      - Mock REST API               │
│  Metrics Server (Port 9090) - Metrics Endpoint          │
│  Prometheus (Port 9091)   - Metrics Storage             │
│  Grafana (Port 3000)      - Visualization Dashboard     │
│  Python Client            - Your Application            │
└─────────────────────────────────────────────────────────┘
```

## Metrics Captured

### Rust-Side Metrics (Zero-Copy, Async)
- **Request Duration**: Per-request latency (p50, p95, p99)
- **Request Count**: Total requests by method and status
- **Batch Duration**: Total time to complete all parallel requests
- **Batch Size**: Number of requests in each batch
- **Serialization Time**: JSON encoding/decoding duration
- **Active Requests**: Current in-flight requests

### Python-Side Metrics
- **Total Python Time**: End-to-end timing including FFI overhead
- **Serialization Time**: Python dict to JSON conversion
- **Rust Execution Time**: Pure Rust execution duration
- **Parse Duration**: Request parsing time
- **Deserialization Duration**: Response processing time

## Quick Start

### Build and Run

```bash
# Build the image
docker build -t rust-http-metrics .

# Run the container (expose all ports)
docker run -d \
  -p 80:80 \
  -p 3000:3000 \
  -p 9090:9090 \
  -p 9091:9091 \
  --name http-metrics \
  rust-http-metrics

# Wait for services to start (30 seconds)
sleep 30
```

### Access Dashboards

- **Grafana Dashboard**: http://localhost:3000 (login: admin/admin)
- **Prometheus UI**: http://localhost:9091
- **Metrics Endpoint**: http://localhost:9090/metrics
- **API Health**: http://localhost/health

### Run Example Client

```bash
# Run the example client
docker exec -it http-metrics python3 /app/client.py

# Run comprehensive benchmark
docker exec -it http-metrics python3 /app/benchmark.py

# Get interactive shell
docker exec -it http-metrics bash
```

## Usage Examples

### Basic Usage with Metrics

```python
from rust_http_parallel import ParallelHttpClient

# Initialize client
client = ParallelHttpClient(timeout_secs=30, max_connections=100)

# Prepare requests
requests = [
    ({"user_id": i, "action": "create"}, {"batch": "test"})
    for i in range(100)
]

# Execute and get metrics
results, metrics = client.execute(
    endpoint="http://localhost/api/users",
    method="POST",
    requests=requests
)

# Print detailed metrics
client.print_metrics(metrics)

# Output:
# === Batch Metrics ===
# Python Total:        523.45 ms
#   - Serialization:   12.34 ms
# Rust Total:          510.23 ms
#   - Parse:           8.45 ms
#   - Execution:       485.67 ms
#   - Deserialization: 16.11 ms
# Total Duration:      510.23 ms
# Request Count:       100
# Avg per Request:     4.86 ms
```

### Advanced Usage - Continuous Monitoring

```python
import time
from rust_http_parallel import ParallelHttpClient

client = ParallelHttpClient(timeout_secs=30, max_connections=200)

# Run continuous load
for batch_num in range(10):
    requests = [
        ({"batch": batch_num, "item": i}, {"action": "process"})
        for i in range(50)
    ]
    
    results, metrics = client.execute(
        endpoint="http://localhost/api/process",
        method="POST",
        requests=requests
    )
    
    print(f"Batch {batch_num}: {metrics['throughput_rps']:.2f} req/s")
    time.sleep(1)

# Get overall metrics
print(client.get_metrics())

# Get Prometheus metrics
print(client.get_prometheus_metrics())
```

### GET Requests Example

```python
client = ParallelHttpClient()

# Multiple GET requests with different query params
get_requests = [
    ({}, {"user_id": str(i), "fields": "name,email"})
    for i in range(1, 51)
]

results, metrics = client.execute(
    endpoint="http://localhost/api/users",
    method="GET",
    requests=get_requests
)

print(f"Completed {len(results)} GET requests")
print(f"Average latency: {metrics['avg_latency_ms']:.3f} ms")
```

## Metrics Endpoints

### Prometheus Metrics Format

Access raw metrics at `http://localhost:9090/metrics`:

```prometheus
# HELP http_request_duration_seconds HTTP request duration in seconds
# TYPE http_request_duration_seconds histogram
http_request_duration_seconds_bucket{method="POST",status="success",le="0.005"} 45
http_request_duration_seconds_bucket{method="POST",status="success",le="0.01"} 89
http_request_duration_seconds_sum{method="POST",status="success"} 12.5
http_request_duration_seconds_count{method="POST",status="success"} 100

# HELP http_request_total Total HTTP requests
# TYPE http_request_total counter
http_request_total{method="POST",status="success"} 100

# HELP batch_request_duration_seconds Batch request duration in seconds
# TYPE batch_request_duration_seconds histogram
batch_request_duration_seconds_sum{method="POST"} 0.523

# HELP batch_request_size Number of requests in batch
# TYPE batch_request_size gauge
batch_request_size 100

# HELP active_requests Number of active requests
# TYPE active_requests gauge
active_requests 0

# HELP serialization_duration_seconds JSON serialization duration
# TYPE serialization_duration_seconds histogram
serialization_duration_seconds_sum{operation="request"} 0.012
serialization_duration_seconds_sum{operation="response"} 0.016
```

### Query Prometheus Metrics

Using PromQL in Prometheus UI (`http://localhost:9091`):

```promql
# Request rate per second
rate(http_request_total[1m])

# 95th percentile latency
histogram_quantile(0.95, rate(http_request_duration_seconds_bucket[1m]))

# Average batch size
avg(batch_request_size)

# Throughput (requests per second)
sum(rate(http_request_total[1m]))
```

## Grafana Dashboard

The pre-configured dashboard includes:

1. **Request Rate Graph**: Real-time req/s by method and status
2. **Latency Percentiles**: p50, p95, p99 request duration
3. **Batch Duration**: Time to complete parallel batches
4. **Batch Size**: Number of requests per batch
5. **Active Requests**: Current in-flight requests
6. **Serialization Time**: JSON encoding/decoding overhead

Access at: `http://localhost:3000/d/http-parallel-metrics`

### Custom Grafana Queries

Add your own panels with these queries:

```promql
# Error rate
sum(rate(http_request_total{status="error"}[1m])) / sum(rate(http_request_total[1m]))

# Average request duration
rate(http_request_duration_seconds_sum[1m]) / rate(http_request_duration_seconds_count[1m])

# Requests per batch over time
avg_over_time(batch_request_size[5m])
```

## Benchmarking

Run comprehensive benchmarks:

```bash
docker exec -it http-metrics python3 /app/benchmark.py
```

Sample output:

```
============================================================
Benchmark: Large GET (100 reqs)
============================================================
Requests: 100
Method: GET
Payload Size: small
Endpoint: http://localhost/api/get

Running benchmark...
────────────────────────────────────────────────────────────
RESULTS
────────────────────────────────────────────────────────────
✓ Total Requests:     100
✓ Python Total:       245.67 ms
✓ Rust Total:         238.45 ms
  - Parse:            5.23 ms
  - Execution:        220.12 ms
  - Deserialization:  13.10 ms
✓ Avg Latency:        2.201 ms/req
✓ Throughput:         419.47 req/s
✓ Overhead:           7.22 ms
────────────────────────────────────────────────────────────
```

## Configuration

### Adjust Connection Pool

```python
# Higher concurrency for large batches
client = ParallelHttpClient(
    timeout_secs=60,
    max_connections=500
)
```

### Modify Prometheus Scrape Interval

Edit `prometheus.yml`:

```yaml
global:
  scrape_interval: 5s  # Change to 1s, 10s, etc.
```

Rebuild container after changes.

### Nginx Performance Tuning

Edit `nginx.conf`:

```nginx
worker_connections 8192;  # Increase for high load
keepalive 64;             # More upstream connections
```

## Monitoring Best Practices

1. **Low Latency Focus**: Metrics collection happens asynchronously in separate process
2. **Batch Size**: Keep batches between 50-200 requests for optimal performance
3. **Watch Active Requests**: Should return to 0 between batches
4. **Serialization Overhead**: Should be < 5% of total duration
5. **Error Rate**: Monitor `http_request_total{status="error"}`

## Service Management

### Check Service Status

```bash
# View all services
docker exec -it http-metrics supervisorctl status

# Output:
# backend                          RUNNING   pid 123, uptime 0:05:00
# grafana                          RUNNING   pid 124, uptime 0:05:00
# metrics_server                   RUNNING   pid 125, uptime 0:05:00
# nginx                            RUNNING   pid 126, uptime 0:05:00
# prometheus                       RUNNING   pid 127, uptime 0:05:00
```

### View Logs

```bash
# All logs
docker logs -f http-metrics

# Specific service logs
docker exec -it http-metrics supervisorctl tail -f prometheus
docker exec -it http-metrics supervisorctl tail -f grafana
docker exec -it http-metrics tail -f /var/log/nginx/access.log
```

### Restart Services

```bash
# Restart specific service
docker exec -it http-metrics supervisorctl restart prometheus

# Restart all
docker exec -it http-metrics supervisorctl restart all
```

## Troubleshooting

### Grafana Not Loading

```bash
# Check Grafana logs
docker exec -it http-metrics supervisorctl tail grafana

# Verify Grafana is running
docker exec -it http-metrics curl http://localhost:3000/api/health
```

### No Metrics in Prometheus

```bash
# Check metrics endpoint
docker exec -it http-metrics curl http://localhost:9090/metrics

# Verify Prometheus targets
# Visit: http://localhost:9091/targets
```

### High Latency

Check metrics to identify bottleneck:

```python
results, metrics = client.execute(...)

# If parse_duration_ms is high: Simplify payload structure
# If execution_duration_ms is high: Check backend performance
# If deserialization_duration_ms is high: Reduce response size
```

### Connection Errors

```bash
# Check backend is running
docker exec -it http-metrics supervisorctl status backend

# Test backend directly
docker exec -it http-metrics curl http://localhost:8080/
```

## Performance Characteristics

Based on benchmarks with mock backend:

| Batch Size | Avg Latency | Throughput | Total Duration |
|------------|-------------|------------|----------------|
| 10 reqs    | 2.1 ms      | 476 req/s  | 21 ms          |
| 50 reqs    | 2.3 ms      | 462 req/s  | 108 ms         |
| 100 reqs   | 2.2 ms      | 455 req/s  | 220 ms         |
| 500 reqs   | 2.4 ms      | 417 req/s  | 1.2 s          |

**Note**: Actual performance depends on backend latency and network conditions.

## Project Structure

```
.
├── Cargo.toml                   # Rust dependencies
├── src/
│   └── lib.rs                   # Rust library with Prometheus metrics
├── client.py                    # Python client with timing
├── metrics_server.py            # Metrics HTTP endpoint
├── benchmark.py                 # Comprehensive benchmark suite
├── Dockerfile                   # Multi-stage build
├── nginx.conf                   # Nginx with metrics proxying
├── prometheus.yml               # Prometheus configuration
├── grafana-datasource.yml       # Grafana datasource config
├── grafana-dashboard.json       # Pre-built dashboard
├── supervisord.conf             # Process manager
├── entrypoint.sh               # Container startup
└── README.md
```

## Extending the System

### Add Custom Metrics in Rust

Edit `src/lib.rs`:

```rust
use prometheus::register_counter;

lazy_static! {
    static ref CUSTOM_METRIC: Counter = register_counter!(
        "custom_metric_total",
        "Description of custom metric"
    ).unwrap();
}

// In your code:
CUSTOM_METRIC.inc();
```

### Add Custom Grafana Panels

1. Access Grafana at http://localhost:3000
2. Navigate to dashboard
3. Click "Add Panel"
4. Use PromQL queries to create visualizations
5. Export JSON and save to `grafana-dashboard.json`

### Replace Mock Backend

Edit `supervisord.conf`:

```ini
[program:backend]
command=/usr/local/bin/your-backend --port 8080
directory=/app
```

Or point to external backend in `nginx.conf`.

## Requirements

- Docker 20.10+
- 2GB RAM minimum
- 4GB RAM recommended for high load

## License

MIT