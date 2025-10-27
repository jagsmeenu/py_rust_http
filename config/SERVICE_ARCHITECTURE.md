# Service Architecture Documentation

## Overview
This document describes the complete service architecture and configuration of the py_rust_http monitoring stack.

## Service Ports

| Service | Port | Purpose |
|---------|------|---------|
| Nginx | 8000 | Frontend reverse proxy |
| Backend Server | 8080 | Flask backend API (internal) |
| Metrics Server | 9090 | Prometheus metrics endpoint |
| Prometheus | 9091 | Prometheus server and UI |
| Grafana | 3000 | Grafana dashboard UI |

## Service Flow

```
Client Request
    ↓
Nginx (port 8000)
    ↓ proxy_pass
Backend Server (port 8080)
    ↓ metrics
Metrics Server (port 9090)
    ↓ scrape
Prometheus (port 9091)
    ↓ query
Grafana (port 3000)
```

## Configuration Files

### 1. nginx.conf
**Location**: `config/nginx.conf`

**Purpose**: Reverse proxy that sits in front of the backend server

**Key Settings**:
- Listens on port 8000
- Proxies `/api/*` requests to backend on port 8080
- Provides `/health` endpoint
- Performance optimizations: keepalive, gzip, buffering
- Upstream: `127.0.0.1:8080` (backend server)

**Issues Fixed**:
- ✅ All configurations are correct

### 2. prometheus.yml
**Location**: `config/prometheus.yml`

**Purpose**: Prometheus scrape configuration

**Key Settings**:
- Global scrape interval: 5s
- Scrape timeout: 4s
- Two scrape jobs:
  1. `rust_http_client` - scrapes metrics from port 9090
  2. `prometheus` - self-monitoring on port 9091

**Issues Fixed**:
- ✅ Changed `localhost` to `127.0.0.1` for consistency
- ✅ Added service labels for better identification
- ✅ Added comments for clarity

### 3. grafana-datasource.yml
**Location**: `config/grafana-datasource.yml`

**Purpose**: Grafana datasource configuration

**Key Settings**:
- Datasource type: Prometheus
- URL: `http://127.0.0.1:9091` (Prometheus server)
- Time interval: 5s
- Set as default datasource

**Issues Fixed**:
- ✅ Changed `localhost` to `127.0.0.1` for consistency
- ✅ Added `httpMethod: POST` for better compatibility

### 4. grafana-dashboards.yml
**Location**: `config/grafana-dashboards.yml`

**Purpose**: Grafana dashboard provisioning configuration

**Key Settings**:
- Dashboard path: `/etc/grafana/provisioning/dashboards`
- Update interval: 10s
- UI updates allowed

**Issues Fixed**:
- ✅ Configuration is correct

### 5. grafana-dashboard.json
**Location**: `config/grafana-dashboard.json`

**Purpose**: HTTP Client metrics dashboard definition

**Panels**:
1. Request Rate (req/s)
2. Request Duration (p95, p50)
3. Batch Size
4. Batch Duration (p95, p50)
5. Active Requests
6. Serialization Duration

**Issues Fixed**:
- ✅ Configuration is correct

### 6. supervisord.conf
**Location**: `docker/supervisord.conf`

**Purpose**: Process manager for all services in Docker

**Services Managed**:
1. nginx - Priority 10
2. backend - Priority 20 (runs `python/backend_server.py`)
3. metrics_server - Priority 25 (runs `python/metrics_server.py`)
4. prometheus - Priority 30
5. grafana - Priority 35

**Issues Fixed**:
- ✅ Fixed backend path from `/app/backend_server.py` to `/app/python/backend_server.py`
- ✅ Fixed metrics_server path from `/app/metrics_server.py` to `/app/python/metrics_server.py`

## Backend Server (backend_server.py)

**Port**: 8080

**Endpoints**:
- `GET /get?user_id=X&action=Y` - Handle GET requests
- `POST /post?action=X&batch=Y` - Handle POST requests with JSON
- `GET /health` - Health check
- `GET /` - Service info

**Configuration**:
- Threaded mode enabled for better performance
- Random delay: 0.01-0.05s per request (simulates processing)

## Metrics Server (metrics_server.py)

**Port**: 9090

**Endpoints**:
- `GET /metrics` - Prometheus metrics endpoint
- `GET /health` - Health check

**Metrics Exposed**:
- `http_request_total` - Total HTTP requests
- `http_request_duration_seconds` - Request duration histogram
- `batch_request_size` - Batch size gauge
- `batch_request_duration_seconds` - Batch duration histogram
- `active_requests` - Active requests gauge
- `serialization_duration_seconds` - Serialization time histogram

## Testing the Services

### Local Testing (without Docker)

1. **Start Backend Server**:
   ```powershell
   python python/backend_server.py
   ```

2. **Start Metrics Server**:
   ```powershell
   python python/metrics_server.py
   ```

3. **Test Backend**:
   ```powershell
   curl http://localhost:8080/health
   curl "http://localhost:8080/get?user_id=123&action=test"
   ```

4. **Test Metrics**:
   ```powershell
   curl http://localhost:9090/metrics
   ```

### Docker Testing

1. **Build and Run**:
   ```powershell
   docker build -t py_rust_http -f docker/Dockerfile .
   docker run -p 8000:8000 -p 3000:3000 -p 9091:9091 -p 9090:9090 py_rust_http
   ```

2. **Access Services**:
   - Backend (via nginx): http://localhost:8000/api/health
   - Metrics: http://localhost:9090/metrics
   - Prometheus: http://localhost:9091
   - Grafana: http://localhost:3000 (admin/admin)

## Summary of Fixes Applied

1. ✅ **prometheus.yml**: 
   - Changed `localhost` to `127.0.0.1` for all targets
   - Added service labels
   - Added clarifying comments

2. ✅ **grafana-datasource.yml**: 
   - Changed `localhost` to `127.0.0.1`
   - Added `httpMethod: POST`

3. ✅ **supervisord.conf**: 
   - Fixed backend server path to include `python/` directory
   - Fixed metrics server path to include `python/` directory

4. ✅ **nginx.conf**: No changes needed - already correct

5. ✅ **grafana-dashboards.yml**: No changes needed - already correct

6. ✅ **grafana-dashboard.json**: No changes needed - already correct

## Verification

All configuration files have been analyzed and fixed. The service architecture is now consistent and properly configured for:
- Proper port mappings
- Correct service discovery
- Proper path references
- Optimal performance settings
