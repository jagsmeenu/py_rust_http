# 🚀 Rust HTTP Parallel Client with Monitoring

A high-performance HTTP client library built with Rust and Python, featuring parallel request execution, Prometheus metrics, and real-time Grafana dashboards.

## ✨ Features

- 🚄 **High-Performance Parallel Requests** - Rust-powered async HTTP client
- 📊 **Real-time Metrics** - Prometheus integration with detailed metrics
- 📈 **Live Dashboards** - Grafana visualization with automatic data generation
- 🐳 **Docker Ready** - Complete containerized setup with all services
- 🔧 **Easy to Use** - Simple Python API wrapping Rust performance
- 🎯 **Production Ready** - Built-in monitoring and observability

## 🎯 Quick Start

### 1. Start the Services

```powershell
# Build and start Docker container with all services
cd docker
docker build -t py_rust_http:latest -f Dockerfile ..
docker run -d -p 8000:8000 -p 8080:8080 -p 9090:9090 -p 9091:9091 -p 3000:3000 --name py_rust_http_container py_rust_http:latest
```

### 2. Access the Services

| Service | URL | Purpose |
|---------|-----|---------|
| **Backend API** | http://localhost:8000 | Main application endpoints |
| **Metrics** | http://localhost:9090/metrics | Prometheus metrics |
| **Prometheus** | http://localhost:9091 | Metrics database |
| **Grafana** | http://localhost:3000 | Dashboard (admin/admin) |

### 3. View Live Metrics

The container automatically generates continuous traffic, so your metrics are always live!

```powershell
# Watch live traffic
docker logs py_rust_http_container -f

# Check current metrics
curl http://localhost:9090/metrics | Select-String "http_request"
```

## 📊 Grafana Dashboard

Create your dashboard by following the step-by-step guide:

👉 **See:** [`docs/CREATE_DASHBOARD_MANUALLY.md`](docs/CREATE_DASHBOARD_MANUALLY.md)

Quick queries to get started:
```promql
# Request rate
rate(http_request_total[1m])

# Total requests
sum(http_request_total)

# Response time (95th percentile)
histogram_quantile(0.95, rate(http_request_duration_seconds_bucket[1m]))
```

## 🔧 Using the Python API

```python
from python.client import ParallelHttpClient

# Initialize client
client = ParallelHttpClient(timeout_secs=30, max_connections=100)

# Prepare requests (params/headers for GET, payload for POST)
requests = [
    ({}, {"user_id": "1", "action": "login"}),  # GET
    ({}, {"user_id": "2", "action": "view"}),
]

# Execute parallel requests
results, metrics = client.execute(
    endpoint="http://localhost:8000/get",
    method="GET",
    requests=requests
)

print(f"✅ Successful: {metrics['successful_requests']}")
print(f"⏱️  Duration: {metrics['total_python_time_ms']}ms")
```

## 📁 Project Structure

```
py_rust_http/
├── src/                    # Rust source code
│   └── lib.rs             # Main Rust library
├── python/                # Python modules
│   ├── client.py          # High-level Python API
│   ├── backend_server.py  # Flask backend server
│   └── metrics_server.py  # Prometheus metrics + traffic generator
├── docker/                # Docker configuration
│   ├── Dockerfile         # Multi-stage build
│   └── supervisord.conf   # Service orchestration
├── config/                # Configuration files
│   ├── prometheus.yml     # Prometheus config
│   ├── grafana-*.yml      # Grafana provisioning
│   └── nginx.conf         # Reverse proxy config
├── docs/                  # Documentation
│   ├── CREATE_DASHBOARD_MANUALLY.md
│   ├── GRAFANA_EXACT_STEPS.md
│   └── INTERNAL_TRAFFIC_GENERATOR.md
└── tests/                 # Test suite
```

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────┐
│           Docker Container                      │
│                                                  │
│  ┌──────────────┐    ┌──────────────┐          │
│  │    Nginx     │───▶│   Backend    │          │
│  │   (8000)     │    │   (8080)     │          │
│  └──────────────┘    └──────────────┘          │
│                                                  │
│  ┌──────────────┐    ┌──────────────┐          │
│  │   Metrics    │◀───│  Prometheus  │          │
│  │   (9090)     │    │   (9091)     │          │
│  └──────────────┘    └──────────────┘          │
│         │                    │                   │
│         │                    ▼                   │
│         └──────────▶  ┌──────────────┐          │
│                       │   Grafana    │          │
│                       │   (3000)     │          │
│                       └──────────────┘          │
└─────────────────────────────────────────────────┘
```

## 🧪 Running Tests

```powershell
# Install test dependencies
pip install pytest

# Run all tests
pytest tests/ -v

# Run specific test
pytest tests/test_client.py -v
```

## 📊 Available Metrics

| Metric | Type | Description |
|--------|------|-------------|
| `http_request_total` | Counter | Total HTTP requests |
| `http_request_duration_seconds` | Histogram | Request latency |
| `batch_request_duration_seconds` | Histogram | Batch processing time |
| `batch_request_size` | Gauge | Requests per batch |
| `active_requests` | Gauge | Currently processing |
| `serialization_duration_seconds` | Histogram | JSON serialization time |

## 📖 Documentation

- 📘 [Quick Start Guide](QUICK_START.md) - Get started in 5 minutes
- 🎨 [Create Grafana Dashboard](docs/CREATE_DASHBOARD_MANUALLY.md) - Step-by-step dashboard creation
- 📊 [Exact Steps for Beginners](docs/GRAFANA_EXACT_STEPS.md) - Visual guide with screenshots descriptions
- 🔧 [Internal Traffic Generator](docs/INTERNAL_TRAFFIC_GENERATOR.md) - How automatic traffic generation works
- 🏗️ [Service Architecture](config/SERVICE_ARCHITECTURE.md) - System design details

## 🛠️ Development

### Build from Source

```powershell
# Install Rust and Python dependencies
pip install maturin

# Build Rust extension
maturin develop --release

# Install Python dependencies
pip install flask prometheus_client requests
```

### Local Development (Without Docker)

```powershell
# Terminal 1: Start backend
python python/backend_server.py

# Terminal 2: Start metrics server
python python/metrics_server.py

# Terminal 3: Run your client code
python your_script.py
```

## 🐳 Docker Commands

```powershell
# Build image
docker build -t py_rust_http:latest -f docker/Dockerfile .

# Run container
docker run -d -p 8000:8000 -p 9090:9090 -p 9091:9091 -p 3000:3000 --name py_rust_http_container py_rust_http:latest

# View logs
docker logs py_rust_http_container -f

# Stop container
docker stop py_rust_http_container

# Remove container
docker rm py_rust_http_container

# Restart container
docker restart py_rust_http_container
```

## 🎯 Use Cases

- ✅ **Load Testing** - Test API endpoints with parallel requests
- ✅ **API Monitoring** - Real-time performance metrics
- ✅ **Batch Processing** - Process multiple requests efficiently
- ✅ **Performance Benchmarking** - Measure and compare response times
- ✅ **System Observability** - Complete metrics and dashboards

## 🤝 Contributing

Contributions are welcome! Please feel free to submit issues or pull requests.

## 📜 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

Built with:
- [Rust](https://www.rust-lang.org/) - Systems programming language
- [PyO3](https://pyo3.rs/) - Python bindings for Rust
- [Tokio](https://tokio.rs/) - Async runtime for Rust
- [Reqwest](https://docs.rs/reqwest/) - HTTP client
- [Prometheus](https://prometheus.io/) - Monitoring system
- [Grafana](https://grafana.com/) - Analytics platform

---

**Made with ❤️ using Rust + Python**
