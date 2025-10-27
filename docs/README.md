# 📚 Documentation Index

Welcome to the documentation for the Rust HTTP Parallel Client project!

## 🚀 Getting Started

| Document | Description |
|----------|-------------|
| [Main README](../Readme.md) | Project overview, features, and quick start |
| [Quick Start Guide](../QUICK_START.md) | Get up and running in 5 minutes |

## 📊 Grafana Dashboard Guides

Complete step-by-step guides for creating your monitoring dashboard:

| Document | Audience | Contents |
|----------|----------|----------|
| [**Create Dashboard Manually**](CREATE_DASHBOARD_MANUALLY.md) | All users | ⭐ Start here! Complete walkthrough with exact steps |
| [**Grafana Exact Steps**](GRAFANA_EXACT_STEPS.md) | Visual learners | Screen-by-screen descriptions of what you'll see |
| [**Grafana Beginner Walkthrough**](GRAFANA_BEGINNER_WALKTHROUGH.md) | Complete beginners | Extended guide with detailed explanations |
| [**Grafana Visual Guide**](GRAFANA_VISUAL_GUIDE.md) | Visual reference | ASCII mockups of the Grafana interface |
| [**Grafana Step by Step**](GRAFANA_STEP_BY_STEP.md) | Methodical approach | Detailed sequential instructions |

### 📈 Quick Dashboard Queries

Once you create your dashboard, use these PromQL queries:

```promql
# Request Rate (requests/second)
rate(http_request_total[1m])

# Total Requests
sum(http_request_total)

# Average Response Time
rate(http_request_duration_seconds_sum[1m]) / rate(http_request_duration_seconds_count[1m])

# 95th Percentile Response Time
histogram_quantile(0.95, rate(http_request_duration_seconds_bucket[1m]))

# Active Requests
active_requests

# Batch Size
batch_request_size
```

## 🏗️ Architecture Documentation

| Document | Topic |
|----------|-------|
| [**Internal Traffic Generator**](INTERNAL_TRAFFIC_GENERATOR.md) | How automatic traffic generation works |
| [**Service Architecture**](../config/SERVICE_ARCHITECTURE.md) | System design and service interactions |
| [**Service Status**](SERVICE_STATUS.md) | Service health and monitoring info |

## 🔧 Configuration Files

Located in the [`config/`](../config/) directory:

| File | Purpose |
|------|---------|
| `prometheus.yml` | Prometheus scrape configuration |
| `grafana-datasource.yml` | Grafana data source provisioning |
| `grafana-dashboards.yml` | Dashboard provisioning (manual creation recommended) |
| `nginx.conf` | Reverse proxy configuration |

## 🐳 Docker Setup

| File | Purpose |
|------|---------|
| [`docker/Dockerfile`](../docker/Dockerfile) | Multi-stage container build |
| [`docker/supervisord.conf`](../docker/supervisord.conf) | Service orchestration |
| [`docker/docker-run.ps1`](../docker/docker-run.ps1) | Windows PowerShell startup script |
| [`docker/docker-run.sh`](../docker/docker-run.sh) | Linux/Mac startup script |

## 🧪 Testing

| File | Purpose |
|------|---------|
| [`tests/test_client.py`](../tests/test_client.py) | Client API tests |
| [`tests/test_backend.py`](../tests/test_backend.py) | Backend server tests |
| [`tests/test_monitoring.py`](../tests/test_monitoring.py) | Metrics and monitoring tests |

## 🔗 Quick Links

- **Access Services:**
  - Backend: http://localhost:8000
  - Metrics: http://localhost:9090/metrics
  - Prometheus: http://localhost:9091
  - Grafana: http://localhost:3000 (admin/admin)

- **View Logs:**
  ```powershell
  docker logs py_rust_http_container -f
  ```

- **Check Metrics:**
  ```powershell
  curl http://localhost:9090/metrics | Select-String "http_request"
  ```

## 📝 Additional Files

| File | Purpose |
|------|---------|
| [GRAFANA_QUICK_START.txt](../GRAFANA_QUICK_START.txt) | Text-only quick reference |
| [GRAFANA_DASHBOARD_GUIDE.md](../GRAFANA_DASHBOARD_GUIDE.md) | Alternative dashboard guide |

## 🆘 Need Help?

1. **Can't see metrics in Grafana?** → Check [Create Dashboard Manually](CREATE_DASHBOARD_MANUALLY.md)
2. **First time using Grafana?** → Start with [Grafana Beginner Walkthrough](GRAFANA_BEGINNER_WALKTHROUGH.md)
3. **Want to see the UI layout?** → Check [Grafana Visual Guide](GRAFANA_VISUAL_GUIDE.md)
4. **Understanding the architecture?** → Read [Internal Traffic Generator](INTERNAL_TRAFFIC_GENERATOR.md)

## 📖 Recommended Reading Order

For new users, we recommend reading in this order:

1. 📘 [Main README](../Readme.md) - Understand what the project does
2. 🚀 [Quick Start Guide](../QUICK_START.md) - Get everything running
3. 📊 [Create Dashboard Manually](CREATE_DASHBOARD_MANUALLY.md) - Set up your dashboard
4. 🏗️ [Internal Traffic Generator](INTERNAL_TRAFFIC_GENERATOR.md) - Understand how it works

---

**Questions?** Feel free to open an issue on GitHub!
