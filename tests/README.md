# 🧪 Test Suite

This directory contains unit and integration tests for the Rust HTTP Parallel Client.

## 📁 Test Files

| File | Type | Description |
|------|------|-------------|
| `test_client.py` | Unit Tests | Tests for `ParallelHttpClient` Python API |
| `test_backend.py` | Integration Tests | Tests for Flask backend server endpoints |
| `__init__.py` | Package Marker | Makes tests directory importable |

## 🚀 Running Tests

### Run All Tests

```powershell
# Using pytest (recommended)
pytest tests/ -v

# Using unittest
python -m unittest discover tests/ -v
```

### Run Specific Test File

```powershell
# Test client only
pytest tests/test_client.py -v

# Test backend only
pytest tests/test_backend.py -v
```

### Run Specific Test Class

```powershell
pytest tests/test_client.py::TestParallelHttpClient -v
```

### Run Single Test Method

```powershell
pytest tests/test_client.py::TestParallelHttpClient::test_client_initialization -v
```

## 📋 Test Categories

### Unit Tests (`test_client.py`)

Tests the Python client wrapper without requiring external services:

- ✅ Client initialization
- ✅ Request validation
- ✅ Metrics structure
- ✅ Prometheus metrics format
- ✅ Request formatting
- ✅ Rust module import

**Requirements:** None (runs standalone)

### Integration Tests (`test_backend.py`)

Tests the backend server API endpoints:

- ✅ Root endpoint (`/`)
- ✅ Health check (`/health`)
- ✅ GET endpoint with parameters
- ✅ POST endpoint with JSON payload
- ✅ Response headers validation

**Requirements:** Backend server running on `localhost:8080`

#### Starting Backend for Integration Tests

```powershell
# Option 1: Using Docker (recommended)
cd scripts
.\start-container.bat

# Option 2: Locally
python python/backend_server.py
```

## 📊 Test Coverage

To run tests with coverage:

```powershell
# Install coverage tools
pip install pytest-cov

# Run with coverage
pytest tests/ --cov=python --cov-report=html

# View report
start htmlcov/index.html
```

## 🐛 Debugging Tests

### Verbose Output

```powershell
pytest tests/ -vv
```

### Show Print Statements

```powershell
pytest tests/ -s
```

### Stop on First Failure

```powershell
pytest tests/ -x
```

### Run Last Failed Tests

```powershell
pytest tests/ --lf
```

## 📝 Writing New Tests

### Unit Test Template

```python
import unittest
from python.client import ParallelHttpClient

class TestNewFeature(unittest.TestCase):
    
    def setUp(self):
        """Set up test fixtures"""
        self.client = ParallelHttpClient()
    
    def test_something(self):
        """Test description"""
        result = self.client.some_method()
        self.assertEqual(result, expected_value)
```

### Integration Test Template

```python
import unittest
import requests

class TestNewEndpoint(unittest.TestCase):
    
    BASE_URL = "http://localhost:8080"
    
    def test_endpoint(self):
        """Test endpoint description"""
        response = requests.get(f"{self.BASE_URL}/endpoint")
        self.assertEqual(response.status_code, 200)
```

## 🔧 Test Dependencies

```powershell
# Install test dependencies
pip install pytest requests
```

## 📖 Related Documentation

- [Main README](../Readme.md) - Project overview
- [Quick Start](../QUICK_START.md) - Getting started guide
- [Monitoring Demo](../scripts/monitoring_demo.py) - Interactive testing tool

## 🎯 CI/CD Integration

These tests are designed to work with CI/CD pipelines:

```yaml
# Example GitHub Actions
- name: Run Tests
  run: |
    pip install pytest requests
    pytest tests/ -v
```

## ✅ Test Status

Current test suite includes:
- **15+ unit tests** covering client functionality
- **8+ integration tests** for backend endpoints
- **100% critical path coverage** for client API

---

**Need help?** Check the [main documentation](../Readme.md) or open an issue!
