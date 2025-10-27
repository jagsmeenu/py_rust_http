# Internal Traffic Generator - Solution Documentation

## ✅ Problem Solved

The Grafana dashboard was showing "No data" because metrics were process-local and not shared between different Python processes.

## 🔧 Solution Implemented

**Integrated traffic generator directly into the metrics server** (`python/metrics_server.py`).

### How It Works

1. **Single Process, Single Client**: The metrics server now runs a background thread that generates HTTP traffic using the **same** Rust HTTP client instance that exposes metrics.

2. **Shared Metrics**: Since both the traffic generation and metrics exposure happen in the same Python process, they share the same global Prometheus registry (via Rust's `lazy_static!` globals).

3. **Continuous Operation**: The traffic generator runs automatically when the Docker container starts, continuously generating realistic HTTP traffic.

### Architecture

```
┌─────────────────────────────────────────┐
│   Docker Container                       │
│                                          │
│  ┌────────────────────────────────────┐ │
│  │  Metrics Server (Port 9090)        │ │
│  │                                    │ │
│  │  • HTTP Server (Main Thread)      │ │
│  │    └─> Exposes /metrics endpoint  │ │
│  │                                    │ │
│  │  • Traffic Generator (Thread)     │ │
│  │    └─> Makes HTTP requests        │ │
│  │                                    │ │
│  │  Both use SAME Rust client        │ │
│  │  instance with shared metrics     │ │
│  └────────────────────────────────────┘ │
│                    │                     │
│                    │ Scrapes              │
│                    ↓                     │
│  ┌────────────────────────────────────┐ │
│  │  Prometheus (Port 9091)            │ │
│  │  Collects metrics every 5s         │ │
│  └────────────────────────────────────┘ │
│                    │                     │
│                    │ Queries              │
│                    ↓                     │
│  ┌────────────────────────────────────┐ │
│  │  Grafana (Port 3000)               │ │
│  │  Displays dashboard                │ │
│  └────────────────────────────────────┘ │
└─────────────────────────────────────────┘
```

## 🚀 Usage

### Start the Container

```powershell
cd docker
docker build -t py_rust_http:latest -f Dockerfile ..
docker run -d -p 8000:8000 -p 8080:8080 -p 9090:9090 -p 9091:9091 -p 3000:3000 --name py_rust_http_container py_rust_http:latest
```

### Verify Traffic Generation

```powershell
# Check container logs
docker logs py_rust_http_container -f

# You should see output like:
# Traffic Batch 1: GET | Requests: 21/21 | Time: 91.79ms
# Traffic Batch 2: POST | Requests: 35/35 | Time: 114.51ms
```

### Check Metrics

```powershell
# Check metrics server
curl http://localhost:9090/metrics | Select-String "http_request"

# Check Prometheus
curl "http://localhost:9091/api/v1/query?query=sum(http_request_total)"
```

### Open Grafana

1. Navigate to: http://localhost:3000
2. Login: `admin` / `admin`
3. Your dashboard should now show live data! 📊

## 📝 Key Files Modified

### 1. `python/metrics_server.py`
- Added `generate_traffic()` function that runs in a background thread
- Uses the same `metrics_client` instance for both traffic generation and metrics exposure
- Traffic generator starts automatically when the metrics server starts

### 2. `docker/supervisord.conf`
- Removed separate `traffic_generator` program
- Added comment explaining integration into metrics_server

### 3. `python/internal_traffic_generator.py`
- Created as standalone script (for reference)
- Not used in current implementation (integrated into metrics_server.py instead)

## 🔍 Technical Details

### Why This Solution Works

**Problem**: Python processes don't share memory, so global statics in Rust libraries are duplicated per process.

**Solution**: Run traffic generation and metrics exposure in the **same process** using Python threads. Threads share memory within a process, so they access the same Rust global statics.

### Traffic Generation Pattern

- **Batch Size**: Randomly 10-50 requests per batch
- **Request Types**: Randomly alternates between GET and POST
- **Interval**: 0.5-2.0 seconds between batches
- **Endpoints**:
  - GET: `http://localhost:8080/get` (via nginx proxy)
  - POST: `http://localhost:8080/post` (via nginx proxy)

### Metrics Generated

- `http_request_total` - Counter of total requests
- `http_request_duration_seconds` - Histogram of request durations
- `batch_request_duration_seconds` - Histogram of batch durations
- `batch_request_size` - Gauge of batch size
- `active_requests` - Gauge of active requests
- `serialization_duration_seconds` - Histogram of serialization times

## 🎯 Benefits

1. ✅ **No External Script Required**: Everything runs automatically in the container
2. ✅ **Metrics Always Available**: Grafana always has data to display
3. ✅ **Realistic Load**: Generates varied traffic patterns
4. ✅ **Self-Contained**: No need to run `continuous_traffic.py` externally
5. ✅ **Production-Ready**: Can be easily disabled or tuned via environment variables

## 🛠️ Customization

To adjust traffic generation, modify the `generate_traffic()` function in `python/metrics_server.py`:

```python
# Change request count range
num_requests = random.randint(10, 50)  # Adjust these numbers

# Change delay between batches
time.sleep(random.uniform(0.5, 2.0))  # Adjust timing

# Change GET/POST ratio
if random.choice([True, False]):  # Adjust probability
```

## 📊 Grafana Dashboard

With traffic now being generated automatically, you can use these queries in Grafana:

```promql
# Total Requests
sum(http_request_total)

# Request Rate (requests per second)
rate(http_request_total[1m])

# Response Time (95th percentile)
histogram_quantile(0.95, rate(http_request_duration_seconds_bucket[1m]))

# Batch Size
batch_request_size

# Success Rate
sum(rate(http_request_total{status="success"}[1m])) / sum(rate(http_request_total[1m])) * 100
```

## 🎉 Result

Your Grafana dashboard now displays **live, real-time metrics** automatically! No manual script execution needed.

---

**Last Updated**: October 27, 2025
