# Service Status Report
**Date**: October 27, 2025  
**Container**: py_rust_http_container  
**Status**: ✅ ALL SERVICES RUNNING

---

## Container Information

| Property | Value |
|----------|-------|
| Container Name | py_rust_http_container |
| Image | py_rust_http:latest |
| Status | Up and Running |
| Uptime | Active |

## Service Status Overview

| Service | Port | Status | Health Check |
|---------|------|--------|--------------|
| Nginx | 8000 | ✅ RUNNING | http://localhost:8000/nginx-health |
| Backend Server | 8080 (internal) | ✅ RUNNING | http://localhost:8000/health |
| Metrics Server | 9090 | ✅ RUNNING | http://localhost:9090/health |
| Prometheus | 9091 | ✅ RUNNING | http://localhost:9091/-/healthy |
| Grafana | 3000 | ✅ RUNNING | http://localhost:3000/api/health |

---

## Detailed Service Information

### 1. Nginx (Reverse Proxy)
- **Port**: 8000
- **Status**: ✅ Running
- **PID**: 23
- **Test Result**: "nginx healthy"
- **Endpoints**:
  - `/nginx-health` - Nginx health check
  - `/health` - Backend health (proxied)
  - `/api/*` - Backend API (proxied)
  - `/` - Backend root (proxied)

### 2. Backend Server (Flask)
- **Port**: 8080 (internal, accessible via nginx on port 8000)
- **Status**: ✅ Running
- **PID**: 24
- **Test Result**: `{"status":"healthy","service":"backend","requests_processed":0}`
- **Endpoints**:
  - `GET /get?user_id=X&action=Y` - GET requests handler
  - `POST /post?action=X&batch=Y` - POST requests handler
  - `GET /health` - Health check
  - `GET /` - Service information

**API Test Result**:
```json
{
  "action": "test",
  "message": "Processed GET request for user 123",
  "method": "GET",
  "request_number": 1,
  "status": "success",
  "timestamp": 1761535894.586341,
  "user_id": "123"
}
```

### 3. Metrics Server (Prometheus Exporter)
- **Port**: 9090
- **Status**: ✅ Running
- **PID**: 25
- **Test Result**: "OK"
- **Endpoints**:
  - `/metrics` - Prometheus metrics endpoint
  - `/health` - Health check

**Metrics Available**:
- `http_request_total` - Total HTTP requests counter
- `http_request_duration_seconds` - Request duration histogram
- `batch_request_size` - Batch size gauge
- `batch_request_duration_seconds` - Batch duration histogram
- `active_requests` - Active requests gauge
- `serialization_duration_seconds` - Serialization time histogram

### 4. Prometheus (Monitoring)
- **Port**: 9091
- **Status**: ✅ Running
- **PID**: 26
- **Version**: 2.48.0
- **Test Result**: HTTP 200 OK
- **Configuration**: `/etc/prometheus/prometheus.yml`
- **Scrape Targets**:
  - `rust_http_client` - Metrics server (127.0.0.1:9090)
  - `prometheus` - Self-monitoring (127.0.0.1:9091)
- **Web UI**: http://localhost:9091

### 5. Grafana (Visualization)
- **Port**: 3000
- **Status**: ✅ Running
- **Version**: 10.2.2
- **Test Result**: `{"commit":"161e3cac5075540918e3a39004f2364ad104d5bb","database":"ok","version":"10.2.2"}`
- **Default Credentials**: admin/admin
- **Datasource**: Prometheus (http://127.0.0.1:9091)
- **Dashboard**: HTTP Parallel Client Metrics (auto-provisioned)
- **Web UI**: http://localhost:3000

---

## Test Commands

### Test All Services
```powershell
# Nginx health
curl http://localhost:8000/nginx-health

# Backend health (via nginx)
curl http://localhost:8000/health

# Backend root (via nginx)
curl http://localhost:8000/

# Backend API (via nginx)
curl "http://localhost:8000/api/get?user_id=123&action=test"

# Metrics server health
curl http://localhost:9090/health

# Metrics endpoint
curl http://localhost:9090/metrics

# Prometheus health
curl http://localhost:9091/-/healthy

# Prometheus Web UI
Start-Process http://localhost:9091

# Grafana health
curl http://localhost:3000/api/health

# Grafana Web UI
Start-Process http://localhost:3000
```

---

## Container Management

### View Logs
```powershell
# All logs
docker logs py_rust_http_container

# Follow logs
docker logs -f py_rust_http_container

# Filter by service
docker logs py_rust_http_container | Select-String "backend"
docker logs py_rust_http_container | Select-String "prometheus"
```

### Check Service Status Inside Container
```powershell
# View running processes
docker exec py_rust_http_container ls -la /var/run/

# Check supervisor status
docker exec py_rust_http_container cat /var/log/supervisor/supervisord.log

# Check nginx status
docker exec py_rust_http_container cat /var/run/nginx.pid
```

### Stop Container
```powershell
docker stop py_rust_http_container
```

### Restart Container
```powershell
docker restart py_rust_http_container
```

### Remove Container
```powershell
docker stop py_rust_http_container
docker rm py_rust_http_container
```

---

## Port Mappings

| Host Port | Container Port | Service |
|-----------|----------------|---------|
| 8000 | 8000 | Nginx |
| 3000 | 3000 | Grafana |
| 9090 | 9090 | Metrics Server |
| 9091 | 9091 | Prometheus |

---

## Service Flow Diagram

```
Client Request
    ↓
[Nginx:8000]
    ↓ (proxy)
[Backend:8080] ───→ [Metrics Server:9090]
                         ↓ (scrape)
                    [Prometheus:9091]
                         ↓ (query)
                    [Grafana:3000]
```

---

## Next Steps

### 1. Access Grafana Dashboard
1. Open browser: http://localhost:3000
2. Login with: admin/admin
3. Navigate to Dashboards → "HTTP Parallel Client Metrics"

### 2. Run the Python Client
```powershell
python python/client.py
```

### 3. View Metrics in Real-Time
- **Prometheus**: http://localhost:9091
- **Metrics Raw**: http://localhost:9090/metrics
- **Grafana Dashboard**: http://localhost:3000

### 4. Monitor Backend Requests
```powershell
# Watch backend logs
docker logs -f py_rust_http_container | Select-String "backend"

# Send test requests
curl "http://localhost:8000/api/get?user_id=456&action=monitor"
```

---

## Troubleshooting

### Service Not Responding
```powershell
# Check if container is running
docker ps -a | Select-String "py_rust_http"

# View recent logs
docker logs py_rust_http_container --tail 50

# Restart container
docker restart py_rust_http_container
```

### Port Already in Use
```powershell
# Check what's using the port (e.g., 8000)
netstat -ano | findstr :8000

# Stop the container and use different ports
docker run -d --name py_rust_http_container `
  -p 8001:8000 -p 3001:3000 -p 9092:9090 -p 9093:9091 `
  py_rust_http
```

### View Detailed Service Logs
```powershell
# Backend logs
docker exec py_rust_http_container cat /var/log/supervisor/backend-stdout*.log

# Nginx logs
docker exec py_rust_http_container cat /var/log/nginx/access.log
docker exec py_rust_http_container cat /var/log/nginx/error.log
```

---

## Summary

✅ **All Services Successfully Started**

The Docker container is running with all 5 services:
1. ✅ Nginx - HTTP reverse proxy
2. ✅ Backend - Flask API server
3. ✅ Metrics - Prometheus metrics exporter
4. ✅ Prometheus - Time-series database
5. ✅ Grafana - Visualization dashboard

All health checks passed and services are responding correctly.

**Ready for testing!** 🚀
