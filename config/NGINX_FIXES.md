# Nginx Configuration Fixes

## Summary
Fixed and enhanced nginx.conf with better error handling, health checks, and performance optimizations.

## Changes Applied

### 1. ✅ Worker Resource Limits
**Added**: `worker_rlimit_nofile 8192`

**Why**: Sets the maximum number of open files for worker processes. This prevents "too many open files" errors under high load, especially important for maintaining persistent connections.

### 2. ✅ Enhanced Upstream Configuration
**Before**:
```nginx
upstream backend {
    server 127.0.0.1:8080;
    keepalive 32;
}
```

**After**:
```nginx
upstream backend {
    server 127.0.0.1:8080 max_fails=3 fail_timeout=30s;
    keepalive 32;
    keepalive_requests 100;
    keepalive_timeout 60s;
}
```

**Why**:
- `max_fails=3 fail_timeout=30s`: Backend server marked as failed after 3 consecutive failed requests, then retried after 30s
- `keepalive_requests 100`: Maximum requests per keepalive connection before closing
- `keepalive_timeout 60s`: How long to keep idle connections open

### 3. ✅ Root Location Handler
**Added**:
```nginx
location / {
    proxy_pass http://backend/;
    proxy_set_header X-Request-ID $request_id;
    proxy_next_upstream error timeout http_500 http_502 http_503 http_504;
    proxy_next_upstream_tries 2;
}
```

**Why**: Previously, only `/api/*` was proxied. Now root path requests are also forwarded to backend, allowing access to backend's root endpoint (`/`).

### 4. ✅ Request ID Tracking
**Added**: `proxy_set_header X-Request-ID $request_id;`

**Why**: Adds unique request ID to each proxied request for better tracing and debugging across services.

### 5. ✅ Error Handling & Retry Logic
**Added**:
```nginx
proxy_next_upstream error timeout http_500 http_502 http_503 http_504;
proxy_next_upstream_tries 2;
```

**Why**: 
- Automatically retries failed requests to backend
- Handles timeout, connection errors, and 5xx HTTP errors
- Maximum 2 retry attempts to prevent infinite loops

### 6. ✅ Separated Health Check Endpoints

**Before**: Single `/health` endpoint returning static "healthy" message

**After**:
```nginx
# Nginx-level health check
location /nginx-health {
    access_log off;
    return 200 "nginx healthy\n";
    add_header Content-Type text/plain;
}

# Backend health check (proxied)
location /health {
    proxy_pass http://backend/health;
    access_log off;
}
```

**Why**:
- `/nginx-health`: Fast check for nginx itself (no backend dependency)
- `/health`: Checks backend server health (includes request counter and service status)
- Better monitoring granularity - can distinguish nginx vs backend issues

## Configuration Overview

### Port Mapping
- **8000**: Nginx listener (external)
- **8080**: Backend server (internal, proxied)

### Location Routing
| Path | Destination | Purpose |
|------|-------------|---------|
| `/api/*` | `http://backend/` | API endpoints (strips /api prefix) |
| `/` | `http://backend/` | Root and other paths |
| `/nginx-health` | Static response | Nginx health check |
| `/health` | `http://backend/health` | Backend health check |

### Performance Features
- ✅ Keepalive connections (32 concurrent)
- ✅ HTTP/1.1 with connection reuse
- ✅ Gzip compression enabled
- ✅ Sendfile optimization
- ✅ TCP optimizations (nopush, nodelay)
- ✅ Request buffering (8x4k buffers)

### Reliability Features
- ✅ Connection pooling with keepalive
- ✅ Automatic retry on errors
- ✅ Backend health monitoring
- ✅ Graceful failure handling
- ✅ Request timeouts (30s)
- ✅ Client body size limit (10M)

## Testing

### Test Nginx Health
```bash
curl http://localhost:8000/nginx-health
# Expected: "nginx healthy"
```

### Test Backend Health (via nginx)
```bash
curl http://localhost:8000/health
# Expected: {"status": "healthy", "service": "backend", "requests_processed": N}
```

### Test API Endpoint
```bash
curl "http://localhost:8000/api/get?user_id=123&action=test"
# Expected: JSON response from backend
```

### Test Root Endpoint
```bash
curl http://localhost:8000/
# Expected: Backend service info JSON
```

## Docker Integration

This configuration is designed to work in the Docker container where:
1. Nginx runs on port 8000 (exposed)
2. Backend server runs on 127.0.0.1:8080 (internal)
3. All services managed by supervisord

The configuration is production-ready with:
- Proper error handling
- Performance optimization
- Health monitoring
- Request tracing
- Graceful degradation

## Benefits

1. **Better Reliability**: Automatic retry on failures
2. **Improved Monitoring**: Separate health checks for nginx vs backend
3. **Enhanced Debugging**: Request ID tracking
4. **Performance**: Optimized keepalive settings
5. **Flexibility**: Root path now accessible (not just /api)
6. **Stability**: Resource limits prevent file descriptor exhaustion
