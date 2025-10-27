# 📊 Grafana Visual Guide - What You'll See

## 🏠 Step 1: Grafana Login Screen

When you open http://localhost:3000, you'll see:

```
┌─────────────────────────────────────────────┐
│                                             │
│            🔷 GRAFANA                       │
│                                             │
│  ┌──────────────────────────────────────┐  │
│  │ Email or username                    │  │
│  │ [admin                             ] │  │
│  └──────────────────────────────────────┘  │
│                                             │
│  ┌──────────────────────────────────────┐  │
│  │ Password                             │  │
│  │ [admin                             ] │  │
│  └──────────────────────────────────────┘  │
│                                             │
│  ┌──────────────────────────────────────┐  │
│  │          [ Log in ]                  │  │
│  └──────────────────────────────────────┘  │
│                                             │
└─────────────────────────────────────────────┘
```

**✏️ Type:** 
- Username: `admin`
- Password: `admin`
- Click "Log in"

---

## 📱 Step 2: Grafana Home Screen

After login, you'll see the Grafana interface:

```
┌────────────────────────────────────────────────────────────────┐
│ ☰ Menu    🏠 Home    🔍 Search    ⚙️ Settings    👤 admin    │
├────┬───────────────────────────────────────────────────────────┤
│ ☰  │                                                            │
│ 🏠 │   Welcome to Grafana                                      │
│ 🔍 │                                                            │
│ 📊 │   Recent dashboards:                                      │
│ ⭐ │   ┌────────────────────────────────────┐                 │
│ 📁 │   │ 📊 HTTP Parallel Client Metrics   │ ← CLICK THIS!   │
│ 🔔 │   └────────────────────────────────────┘                 │
│ ⚙️  │                                                            │
│    │                                                            │
└────┴───────────────────────────────────────────────────────────┘
```

**Left Sidebar Icons:**
- ☰ **Menu** - Expand/collapse sidebar
- 🏠 **Home** - Back to home page
- 🔍 **Search** - Find dashboards
- 📊 **Dashboards** - List all dashboards (click here if you don't see the dashboard)
- ⭐ **Starred** - Your favorites
- 📁 **Explore** - Query data
- 🔔 **Alerting** - Set up alerts
- ⚙️ **Configuration** - Settings

---

## 📊 Step 3: Your Dashboard Layout

Your "HTTP Parallel Client Metrics" dashboard has **4 panels**:

```
┌─────────────────────────────────────────────────────────────────────────────┐
│  HTTP Parallel Client Metrics                    🕐 Last 6 hours ▼  🔄 ▼   │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│  ┌───────────────────────────────┐  ┌──────────────────────────────────┐  │
│  │ 📈 Request Rate (req/s)       │  │ ⏱️  Request Duration (s)          │  │
│  │                               │  │                                   │  │
│  │     ╱╲    ╱╲                  │  │    ───  p95                       │  │
│  │    ╱  ╲  ╱  ╲    ╱╲           │  │   ─ ─   p50                       │  │
│  │   ╱    ╲╱    ╲  ╱  ╲          │  │                                   │  │
│  │  ╱            ╲╱    ╲         │  │                                   │  │
│  │                                │  │                                   │  │
│  │ GET - success                 │  │                                   │  │
│  │ POST - success                │  │                                   │  │
│  └───────────────────────────────┘  └──────────────────────────────────┘  │
│                                                                              │
│  ┌───────────────────────────────┐  ┌──────────────────────────────────┐  │
│  │ 📦 Batch Size                 │  │ 🔄 Active Requests                │  │
│  │                               │  │                                   │  │
│  │    ▂▅▃▇▅▂▄▆                   │  │    ▁▃▂▁▂▃▁▂                       │  │
│  │   ▄████████▅▃                 │  │   ████████                        │  │
│  │  ████████████▆▅               │  │  █████████                        │  │
│  │ ███████████████▃              │  │ ██████████                        │  │
│  │                                │  │                                   │  │
│  │ Batch Size                    │  │ Active requests                   │  │
│  └───────────────────────────────┘  └──────────────────────────────────┘  │
│                                                                              │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## 🎯 Step 4: Understanding Each Panel

### Panel 1: Request Rate (req/s) 📈
**Top-Left Corner**

```
Shows: How many HTTP requests per second
Colors:
  🟢 Green line = GET requests
  🔵 Blue line = POST requests
  
Expected: 10-30 requests/second
Pattern: Wavy lines going up and down

What to look for:
✅ Lines moving = Traffic is flowing
❌ Flat lines = No traffic
```

### Panel 2: Request Duration (s) ⏱️
**Top-Right Corner**

```
Shows: How long requests take to complete
Lines:
  ━━━ Solid = 95th percentile (p95)
  ╌╌╌ Dashed = 50th percentile (p50 / median)
  
Expected: 0.05 - 0.15 seconds
Pattern: Relatively stable horizontal lines

What to look for:
✅ Low values (close to 0) = Fast responses
❌ High spikes = Performance issues
```

### Panel 3: Batch Size 📦
**Bottom-Left Corner**

```
Shows: Number of requests in each batch
Range: 10 - 50 requests per batch
Pattern: Varying bar heights (random)

What to look for:
✅ Bars at different heights = Working correctly
❌ All same height = Something might be stuck
```

### Panel 4: Active Requests 🔄
**Bottom-Right Corner**

```
Shows: Requests currently being processed
Range: 0 - 5 active requests
Pattern: Quick spikes up and down

What to look for:
✅ Rapid changes = Requests completing quickly
❌ Stuck at high number = Requests hanging
```

---

## 🎮 Step 5: Interactive Features

### Time Range Picker (Top-Right)
```
┌─────────────────────────┐
│  🕐 Last 6 hours    ▼  │  ← Click here
└─────────────────────────┘

Options:
  ⏱️  Last 5 minutes     (Best for live monitoring)
  ⏱️  Last 15 minutes    (Good default)
  ⏱️  Last 1 hour
  ⏱️  Last 6 hours
  ⏱️  Last 24 hours
  ⏱️  Last 7 days
```

### Auto-Refresh (Top-Right)
```
┌─────────────────────┐
│  🔄 Off         ▼  │  ← Click here
└─────────────────────┘

Options:
  🔄 Off
  🔄 5s      ← Refreshes every 5 seconds (recommended!)
  🔄 10s     ← Refreshes every 10 seconds
  🔄 30s
  🔄 1m
```

### Zoom into Graph
```
1. Click and drag across any graph
2. The graph will zoom into that time period
3. Double-click to zoom back out
```

---

## ✅ Success Checklist

You should see:
- ✅ **Moving lines** on all graphs (not flat)
- ✅ **Recent timestamps** on the X-axis
- ✅ **Numbers changing** when auto-refresh is on
- ✅ **Green/blue colors** indicating successful requests
- ✅ **"Last updated" showing recent time** (like "a few seconds ago")

If you see **"No data"**:
1. ⏳ Wait 15-20 seconds (Prometheus scrapes every 5s)
2. 🔄 Click the refresh button manually
3. 🕐 Change time range to "Last 5 minutes"
4. ✅ Enable auto-refresh to "5s"

---

## 🎨 Customization Tips

### Change Panel Size
```
1. Hover over bottom-right corner of panel
2. See resize handle (⋮)
3. Click and drag to resize
```

### View Single Panel (Full Screen)
```
1. Click panel title
2. Select "View" from menu
3. Press ESC to go back
```

### Rearrange Panels
```
1. Click panel title
2. Drag to new position
3. Release to drop
```

### Save Changes
```
Top-right corner:
┌────────────┐
│ 💾 Save   │  ← Click here
└────────────┘
```

---

## 🆘 Quick Troubleshooting

| Problem | Solution |
|---------|----------|
| "No data" | Wait 15 seconds, change time to "Last 5 min" |
| Can't login | Use admin/admin |
| Dashboard not found | Click Dashboards (📊) → Search "HTTP" |
| Graphs are blank | Enable auto-refresh, check time range |
| Lines not moving | Verify traffic generator: `docker logs py_rust_http_container` |

---

## 📱 Mobile/Tablet View

Grafana is responsive! On smaller screens:
- Panels stack vertically
- Sidebar collapses to icons only
- Tap panel title to expand options

---

## 🎓 Next Steps

Once comfortable, try:
1. ✏️ Edit a panel (click title → Edit)
2. ➕ Add a new panel (top toolbar → Add → Visualization)
3. 🔔 Set up alerts (edit panel → Alert tab)
4. 📊 Try different visualization types (Stat, Gauge, Bar)
5. 🎨 Customize colors and thresholds

---

## 🔗 Quick Links

- **Your Dashboard:** http://localhost:3000/d/http-client
- **Prometheus:** http://localhost:9091
- **Metrics Endpoint:** http://localhost:9090/metrics

---

**🎉 Enjoy your live metrics dashboard!**

For detailed step-by-step instructions, see: `GRAFANA_BEGINNER_WALKTHROUGH.md`

**Last Updated:** October 27, 2025
