# 🎓 Grafana Dashboard - Complete Beginner's Walkthrough

## Step 1: Open Grafana 🌐

I've already opened Grafana for you! You should see it in VS Code's Simple Browser, or you can open it in your regular browser:

**URL:** http://localhost:3000

## Step 2: Login 🔐

You'll see a login screen:

**Enter these credentials:**
- **Username:** `admin`
- **Password:** `admin`

Click the **"Log in"** button.

> 💡 **Note:** You might see a prompt asking you to change your password. You can click **"Skip"** for now.

## Step 3: Navigate to Your Dashboard 📊

After logging in, you should automatically see the **"HTTP Parallel Client Metrics"** dashboard. If not, follow these steps:

### Option A: If you see the dashboard already
✅ You're done! Skip to Step 4.

### Option B: Find the dashboard manually

1. **Look at the left sidebar** (dark panel on the left)
2. **Click the "Dashboards" icon** (📊 looks like four squares)
3. You'll see a list of dashboards
4. **Click on "HTTP Parallel Client Metrics"**

### Option C: Use the Search

1. **Click the Search icon** (🔍) in the left sidebar
2. **Type:** `HTTP` or `metrics`
3. **Click on "HTTP Parallel Client Metrics"** from the results

## Step 4: Understanding Your Dashboard 📈

Your dashboard has **4 main panels**:

### Panel 1: Request Rate (req/s) 📊
**Location:** Top-left
**What it shows:** How many requests per second are being made
**Colors:** 
- Different lines for GET and POST requests
- Green = Success

### Panel 2: Request Duration (s) ⏱️
**Location:** Top-right
**What it shows:** How long requests take to complete
**Lines:**
- p95 = 95% of requests complete in this time
- p50 = Median response time (50% faster, 50% slower)

### Panel 3: Batch Size 📦
**Location:** Bottom-left
**What it shows:** Number of requests in each batch
**Range:** Should vary between 10-50 requests

### Panel 4: Active Requests 🔄
**Location:** Bottom-right
**What it shows:** Number of requests currently being processed

## Step 5: Interact with Your Dashboard 🎮

### Zoom In/Out
- **Click and drag** on any graph to zoom into a time range
- **Double-click** to zoom back out

### Change Time Range
1. **Look at the top-right corner** of the dashboard
2. You'll see something like "Last 6 hours" with a clock icon
3. **Click it** to open the time picker
4. **Select:**
   - "Last 5 minutes" - for recent data
   - "Last 15 minutes" - good default
   - "Last 1 hour" - for longer trends

### Enable Auto-Refresh 🔄
1. **Look at the top-right corner** (next to the time range)
2. **Click the dropdown** that shows refresh interval
3. **Select "10s"** or "5s"
4. Now your dashboard will update automatically!

### View Panel Details
- **Click on a panel title** to open a menu
- Select **"View"** to see just that panel
- Press **"Esc"** to go back

## Step 6: Verify Data is Flowing ✅

You should see:
- **📈 Lines moving** on the graphs
- **🔢 Numbers changing** if you have auto-refresh on
- **✅ Recent timestamps** (not "No data")

### What Each Graph Should Show:

#### Request Rate Panel
```
Should show: ~20-30 requests per second
Pattern: Somewhat steady with variations
```

#### Request Duration Panel
```
Should show: 0.05-0.15 seconds
Pattern: Relatively stable lines
```

#### Batch Size Panel
```
Should show: Values between 10-50
Pattern: Varying height (random batch sizes)
```

#### Active Requests Panel
```
Should show: 0-5 active requests
Pattern: Spikes up and down quickly
```

## Step 7: Customize Your View (Optional) 🎨

### Change Panel Size
1. **Hover over the bottom-right corner** of any panel
2. You'll see a **resize handle** (⋮)
3. **Click and drag** to resize

### Rearrange Panels
1. **Click the panel title**
2. **Drag it** to a new location

### Save Your Changes
1. **Click the "Save" icon** (💾 disk) at the top-right
2. **Add a note** (optional): "Customized layout"
3. **Click "Save"**

## 🆘 Troubleshooting

### "No data" showing?
✅ **Already Fixed!** Your container has an internal traffic generator running.

Just wait 10-15 seconds for Prometheus to scrape the metrics.

### Can't login?
**Credentials:** 
- Username: `admin`
- Password: `admin`

### Dashboard not found?
**Run this command to verify:**
```powershell
docker exec py_rust_http_container ls -la /etc/grafana/provisioning/dashboards/
```

### Graphs are flat/empty?
1. Change time range to "Last 5 minutes"
2. Click the refresh icon (🔄) manually
3. Enable auto-refresh
4. Check that traffic generator is running:
   ```powershell
   docker logs py_rust_http_container | Select-String "Traffic Batch"
   ```

## 📊 Understanding the Metrics

### What am I looking at?

Your dashboard shows **real-time performance metrics** of the HTTP client:

- **Request Rate**: How fast requests are being processed
- **Duration**: How long each request takes
- **Batch Size**: How many requests are bundled together
- **Active Requests**: Current workload

### Why is this useful?

- 🐛 **Debug performance issues**: See if requests are slow
- 📈 **Monitor trends**: Watch patterns over time
- ⚠️ **Spot problems**: Sudden spikes or drops indicate issues
- ✅ **Validate changes**: See impact of code changes in real-time

## 🎓 Next Steps - Learn More

### Add a New Panel
1. **Click "Add"** at the top of the dashboard
2. **Click "Visualization"**
3. **Select "Prometheus"** as data source
4. **Enter a query** (see examples below)

### Useful Queries to Try

```promql
# Total requests ever
sum(http_request_total)

# Success rate as percentage
sum(rate(http_request_total{status="success"}[1m])) / sum(rate(http_request_total[1m])) * 100

# Average response time
rate(http_request_duration_seconds_sum[1m]) / rate(http_request_duration_seconds_count[1m])

# Requests by method
sum by(method) (rate(http_request_total[1m]))
```

### Change Visualization Type
In the panel editor, you can choose:
- **Time series** (line graphs) - trends over time
- **Stat** (big number) - single value
- **Gauge** - progress indicator
- **Bar chart** - comparisons
- **Table** - detailed data

### Create Alerts
1. Edit a panel
2. Click the **"Alert"** tab
3. Set conditions (e.g., "Alert if request rate < 5")
4. Configure notifications

## 📚 Quick Reference

| Action | How To |
|--------|--------|
| Open dashboard | Left sidebar → Dashboards → HTTP Parallel Client Metrics |
| Change time range | Top-right → Clock icon → Select range |
| Auto-refresh | Top-right → Refresh dropdown → 5s or 10s |
| Zoom graph | Click and drag on graph |
| Reset zoom | Double-click on graph |
| View one panel | Click panel title → View |
| Edit panel | Click panel title → Edit |
| Add panel | Top toolbar → Add → Visualization |
| Save changes | Top-right → Save icon (💾) |
| Refresh data | Top-right → Refresh icon (🔄) |

## 🎉 You're All Set!

Your Grafana dashboard is now displaying **live metrics** from your HTTP parallel client!

### What You Have:
- ✅ Real-time traffic generation
- ✅ Metrics collection via Prometheus
- ✅ Beautiful visualizations in Grafana
- ✅ Auto-refreshing dashboard

### Quick Access:
- **Grafana Dashboard:** http://localhost:3000
- **Prometheus:** http://localhost:9091
- **Metrics Endpoint:** http://localhost:9090/metrics

---

**Enjoy exploring your data!** 📊✨

If you want to learn more advanced features, check out the official [Grafana Documentation](https://grafana.com/docs/grafana/latest/).

**Last Updated:** October 27, 2025
