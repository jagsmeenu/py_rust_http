# Quick Start Guide

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- Rust 1.70+
- Docker (optional)

## 📦 Installation

### 1. Build the Rust Extension
```bash
# Install maturin if not already installed
pip install maturin

# Build and install the Rust extension
maturin develop --release
```

### 2. Install Python Dependencies
```bash
pip install flask requests pytest
```

## 🏃 Running the Application

### Start the Backend Server
```bash
python python/backend_server.py
```
Server runs on: `http://localhost:8080`

### Start the Metrics Server
```bash
python python/metrics_server.py
```
Metrics available at: `http://localhost:8001/metrics`

### Run the Client
```python
from python.client import ParallelHttpClient

# Initialize client
client = ParallelHttpClient(timeout_secs=30, max_connections=100)

# Prepare requests
requests = [
    ({"user_id": "1", "action": "login"}, {}),  # (params, headers)
    ({"user_id": "2", "action": "view"}, {}),
]

# Execute parallel requests
results, metrics = client.execute(
    endpoint="http://localhost:8080/get",
    method="GET",
    requests=requests
)

print(f"Successful requests: {metrics['successful_requests']}")
print(f"Total time: {metrics['total_python_time_ms']}ms")
```

## 🧪 Running Tests

```bash
# Run all tests
pytest tests/

# Run specific test file
pytest tests/test_client.py

# Run with verbose output
pytest tests/ -v
```

## 🐳 Docker Deployment

### Windows
```powershell
.\scripts\start-container.bat
```

### Linux/Mac
```bash
chmod +x docker/docker-run.sh
./docker/docker-run.sh
```

### Manual Docker Commands
```bash
# Build image
docker build -f docker/Dockerfile -t py_rust_http .

# Run container
docker run -d \
  -p 8080:8080 \
  -p 8001:8001 \
  -p 9090:9090 \
  -p 3000:3000 \
  --name py_rust_http \
  py_rust_http
```

## 📊 Monitoring

### Prometheus
- URL: `http://localhost:9090`
- Metrics endpoint: `http://localhost:8001/metrics`

### Grafana
- URL: `http://localhost:3000`
- Default credentials: admin/admin
- Pre-configured dashboard available

## 📁 Project Structure

```
py_rust_http/
├── python/          # Python source code
├── src/            # Rust source code  
├── tests/          # Test files
├── docker/         # Docker configuration
├── config/         # Configuration files
└── scripts/        # Utility scripts
```

See `STRUCTURE.md` for detailed documentation.

## 🔧 Common Commands

| Task | Command |
|------|---------|
| Build Rust (dev) | `maturin develop` |
| Build Rust (release) | `maturin develop --release` |
| Run tests | `pytest tests/` |
| Start backend | `python python/backend_server.py` |
| Start metrics | `python python/metrics_server.py` |
| Build Docker | `docker build -f docker/Dockerfile -t py_rust_http .` |

## 📚 Documentation

- **README.md** - Main project documentation
- **STRUCTURE.md** - Detailed project structure
- **MIGRATION.md** - Guide for adapting to new structure
- **Cargo.toml** - Rust dependencies
- **setup.py** - Python package configuration

## 🆘 Troubleshooting

### Import Errors
Make sure to use the new import paths:
```python
from python.client import ParallelHttpClient  # ✅ Correct
from client import ParallelHttpClient         # ❌ Old path
```

### Module Not Found
Ensure you've built the Rust extension:
```bash
maturin develop --release
```

### Port Already in Use
Check if services are running:
```bash
# Windows
netstat -ano | findstr :8080

# Linux/Mac
lsof -i :8080
```

### Docker Build Fails
Make sure you're using the correct Dockerfile path:
```bash
docker build -f docker/Dockerfile -t py_rust_http .
```

## 💡 Tips

1. **Development Mode**: Use `maturin develop` for faster iteration
2. **Release Mode**: Use `maturin develop --release` for production
3. **Watch Mode**: Use `maturin develop --watch` for auto-rebuild
4. **Clean Build**: Delete `target/` directory and rebuild

## 📞 Support

For issues or questions:
1. Check existing documentation
2. Review test files for usage examples
3. Check the GitHub issues page
