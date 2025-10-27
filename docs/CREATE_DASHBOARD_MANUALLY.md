# 🎨 Create Your Dashboard Manually - Step by Step

Since the dashboard isn't showing automatically, let's create it together! This is actually a great learning experience. 😊

## 📍 Step 1: Login to Grafana

1. Go to: **http://localhost:3000**
2. Username: `admin`
3. Password: `admin`
4. Click **"Log in"**

---

## ➕ Step 2: Create a New Dashboard

After logging in:

1. **Look at the left sidebar** (the dark panel on the left)
2. **Click the "+" icon** (Plus sign) or **"Dashboards"** icon
3. **Click "New Dashboard"** or **"Create Dashboard"**
4. You'll see a button that says **"+ Add visualization"**
5. **Click "+ Add visualization"**

---

## 🔌 Step 3: Select Data Source

You'll see a screen asking **"Select data source"**:

1. **Click on "Prometheus"** from the list
   - If you don't see it, look for a data source with "Prometheus" in the name

---

## 📊 Step 4: Create Panel 1 - Request Rate

Now you're in the panel editor!

### Bottom Section (Query):
1. **Find the query box** (it might say "Metric" or "Enter a PromQL query")
2. **Type this EXACTLY:**
   ```
   rate(http_request_total[1m])
   ```
3. **Press Enter** or click outside the box

### You should see a graph appear! 🎉

### Right Panel (Settings):
1. **Find "Panel options"** section (on the right)
2. **Panel Title** field: Type `Request Rate (req/s)`
3. **At the top**, you might see visualization types - keep it as **"Time series"** (or "Graph")

### Save This Panel:
1. **Click "Apply"** button (usually top-right, blue button)

---

## ➕ Step 5: Add Panel 2 - Response Time

Back on your dashboard:

1. **Click "Add"** button at the top
2. **Click "Visualization"**
3. **Select "Prometheus"** again

### Query:
```
histogram_quantile(0.95, rate(http_request_duration_seconds_bucket[1m]))
```

### Add Second Query (Optional - shows median):
1. **Click "+ Query"** or "+ Add query" button
2. Enter:
   ```
   histogram_quantile(0.50, rate(http_request_duration_seconds_bucket[1m]))
   ```

### Panel Settings:
- **Title**: `Response Time (95th percentile)`
- **Click "Apply"**

---

## ➕ Step 6: Add Panel 3 - Total Requests

1. **Add** → **Visualization** → **Prometheus**

### Query:
```
sum(http_request_total)
```

### Panel Settings:
- **Title**: `Total HTTP Requests`
- **Visualization type**: Change to **"Stat"** (big number display)
  - Look for visualization picker at the top (icons showing different chart types)
  - Click the one that looks like a big number
- **Click "Apply"**

---

## ➕ Step 7: Add Panel 4 - Batch Size

1. **Add** → **Visualization** → **Prometheus**

### Query:
```
batch_request_size
```

### Panel Settings:
- **Title**: `Batch Size`
- Keep as **"Time series"**
- **Click "Apply"**

---

## 💾 Step 8: Save Your Dashboard

1. **Look at the top-right corner**
2. **Click the "Save" icon** (💾 disk) or **"Save dashboard"** button
3. **Enter a name**: `HTTP Parallel Client Metrics`
4. **Click "Save"**

---

## 🎨 Step 9: Enable Auto-Refresh

To see live data:

1. **Look at the top-right corner**
2. **Find the refresh dropdown** (might show a ⏱️ icon or "Off")
3. **Click it**
4. **Select "5s"** (refreshes every 5 seconds)

---

## ⏰ Step 10: Set Time Range

1. **Top-right corner**, click the **time range** (might say "Last 6 hours")
2. **Select "Last 15 minutes"** or **"Last 5 minutes"**

---

## ✅ Verify Data is Showing

You should now see:
- ✅ **Lines moving** on the graphs
- ✅ **Numbers showing** in the panels
- ✅ **"Request Rate" graph showing ~20-30 req/s**
- ✅ **"Total Requests" showing a big number (thousands)**

---

## 🎯 Quick Queries Reference

If you want to add more panels, here are useful queries:

### Active Requests
```
active_requests
```

### Success Rate (%)
```
sum(rate(http_request_total{status="success"}[1m])) / sum(rate(http_request_total[1m])) * 100
```

### Requests by Method
```
sum by(method) (rate(http_request_total[1m]))
```

### Average Response Time
```
rate(http_request_duration_seconds_sum[1m]) / rate(http_request_duration_seconds_count[1m])
```

### Batch Duration (p95)
```
histogram_quantile(0.95, rate(batch_request_duration_seconds_bucket[1m]))
```

---

## 🆘 Troubleshooting

### "No data" in panels?
1. ✅ Make sure traffic is generating:
   ```powershell
   docker logs py_rust_http_container | Select-String "Traffic Batch" -Last 5
   ```
2. ✅ Wait 10-15 seconds for Prometheus to scrape
3. ✅ Change time range to "Last 5 minutes"
4. ✅ Click refresh icon manually

### Can't find Prometheus data source?
1. Go to **Configuration** (⚙️ icon on left sidebar)
2. Click **"Data sources"**
3. You should see **"Prometheus"** listed
4. If not, you may need to add it:
   - Click **"Add data source"**
   - Select **"Prometheus"**
   - URL: `http://localhost:9091`
   - Click **"Save & Test"**

### Query returns error?
- Make sure you copied the query exactly (no extra spaces)
- Queries are case-sensitive
- Check that Prometheus URL is correct

---

## 🎓 Tips for Success

1. **One panel at a time** - Don't rush, create each panel carefully
2. **Test queries** - You should see data immediately when you enter a query
3. **Use Apply** - Always click "Apply" to save each panel
4. **Save often** - Click the Save dashboard button frequently
5. **Experiment** - Try different visualization types!

---

## 📹 Visual Flow

```
Login → Create Dashboard → Add Visualization → 
Select Prometheus → Enter Query → See Graph → 
Click Apply → Repeat for more panels → Save Dashboard
```

---

## 🎉 Success!

Once done, you'll have a beautiful dashboard showing:
- 📈 Live request rates
- ⏱️ Response times  
- 📊 Total request counts
- 📦 Batch sizes
- 🔄 And more!

**Take your time and enjoy creating your first Grafana dashboard!** 🚀

---

**Questions?** Refer to `GRAFANA_BEGINNER_WALKTHROUGH.md` for more details.

**Last Updated:** October 27, 2025
