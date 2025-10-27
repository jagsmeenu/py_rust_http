# 📊 Grafana Dashboard Guide

## Quick Start

### 1. Access Grafana
Open your browser and navigate to:
```
http://localhost:3000
```

**Login Credentials:**
- Username: `admin`
- Password: `admin`

(You may be prompted to change the password on first login - you can skip this)

### 2. Generate Traffic

The dashboard needs active traffic to display metrics. Run the traffic generator:

```powershell
python .\continuous_traffic.py
```

This will continuously make HTTP requests in the background, populating the dashboard with real-time data.

### 3. Create a Simple Dashboard

#### Option A: Use the Grafana UI

1. Click the **"+"** icon in the left sidebar
2. Select **"Dashboard"**
3. Click **"Add visualization"**
4. Select **"Prometheus"** as the data source
5. Add a panel with this query for **Request Rate**:
   ```promql
   rate(http_request_total[1m])
   ```
6. Add another panel for **Request Duration (95th percentile)**:
   ```promql
   histogram_quantile(0.95, rate(http_request_duration_seconds_bucket[1m]))
   ```
7. Add a panel for **Total Requests**:
   ```promql
   sum(http_request_total)
   ```
8. Click **"Save dashboard"** and give it a name

#### Option B: Import Pre-configured Dashboard

The project includes a pre-configured dashboard at `config/grafana-dashboard.json`. However, it needs to be properly provisioned.

##

 🎯 Viewing Live Metrics

### Available Prometheus Metrics

Our Rust HTTP client exposes these metrics:

| Metric | Type | Description |
|--------|------|-------------|
| `http_request_total` | Counter | Total number of HTTP requests |
| `http_request_duration_seconds` | Histogram | Request duration in seconds |
| `batch_request_duration_seconds` | Histogram | Batch processing duration |
| `batch_request_size` | Gauge | Number of requests in each batch |
| `active_requests` | Gauge | Currently active requests |
| `serialization_duration_seconds` | Histogram | JSON serialization time |

### Useful PromQL Queries

**Request Rate (requests per second):**
```promql
rate(http_request_total[1m])
```

**Request Rate by Method:**
```promql
rate(http_request_total[1m]) by (method)
```

**Average Request Duration:**
```promql
rate(http_request_duration_seconds_sum[1m]) / rate(http_request_duration_seconds_count[1m])
```

**95th Percentile Request Duration:**
```promql
histogram_quantile(0.95, rate(http_request_duration_seconds_bucket[1m]))
```

**50th Percentile (Median) Request Duration:**
```promql
histogram_quantile(0.50, rate(http_request_duration_seconds_bucket[1m]))
```

**Total Requests:**
```promql
sum(http_request_total)
```

**Success Rate:**
```promql
sum(rate(http_request_total{status="success"}[1m])) / sum(rate(http_request_total[1m])) * 100
```

## 🛠️ Troubleshooting

### No Data in Dashboard

**Issue:** Dashboard shows "No data"

**Solutions:**
1. Ensure traffic generator is running:
   ```powershell
   python .\continuous_traffic.py
   ```

2. Check that the backend server is responding:
   ```powershell
   curl http://localhost:8000
   ```

3. Verify Prometheus is accessible:
   ```powershell
   curl http://localhost:9091
   ```

### Metrics Not Updating

**Issue:** Metrics are stale or not updating

**Note:** Currently, the metrics are generated in the Python client process but need to be exposed to Prometheus. The global Rust metrics are accessible but not automatically scraped.

**Workaround:** The metrics are being generated and accumulated in the Rust library. You can verify they're working by running:
```powershell
python .\test_metrics.py
```

### Can't Access Grafana

**Issue:** http://localhost:3000 is not accessible

**Solutions:**
1. Check if the Docker container is running:
   ```powershell
   docker ps
   ```

2. Restart the container if needed:
   ```powershell
   docker restart py_rust_http_container
   ```

## 📈 Dashboard Panel Ideas

### Simple 4-Panel Dashboard

1. **Total Requests** (Stat panel)
   - Query: `sum(http_request_total)`
   - Visualization: Stat
   - Show: Current value

2. **Request Rate** (Time series)
   - Query: `rate(http_request_total[1m])`
   - Visualization: Time series
   - Legend: `{{method}} - {{status}}`

3. **Response Time (p95)** (Time series)
   - Query: `histogram_quantile(0.95, rate(http_request_duration_seconds_bucket[1m]))`
   - Visualization: Time series
   - Unit: seconds (s)

4. **Batch Size** (Gauge)
   - Query: `batch_request_size`
   - Visualization: Gauge
   - Show: Current value

## 🎨 Dashboard Customization Tips

1. **Time Range:** Use the time picker in the top-right to adjust the time window
2. **Auto Refresh:** Enable auto-refresh (5s, 10s, 30s) to see live updates
3. **Panel Options:** Click on a panel title → Edit to customize
4. **Thresholds:** Set color thresholds for gauges and stats (green/yellow/red)
5. **Units:** Configure proper units (seconds, requests/sec, percentage)

## 💡 Next Steps

1. **Customize Panels:** Add more panels for detailed insights
2. **Create Alerts:** Set up Grafana alerts for high latency or error rates
3. **Multiple Dashboards:** Create separate dashboards for different views (overview, details, errors)
4. **Variables:** Add dashboard variables to filter by method, status, etc.

## 📚 Resources

- [Grafana Documentation](https://grafana.com/docs/grafana/latest/)
- [PromQL Basics](https://prometheus.io/docs/prometheus/latest/querying/basics/)
- [Dashboard Best Practices](https://grafana.com/docs/grafana/latest/dashboards/build-dashboards/best-practices/)

---

**Happy Monitoring! 📊✨**
