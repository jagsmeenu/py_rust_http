# 🎓 Grafana Dashboard - Complete Beginner's Guide

## Step-by-Step Navigation to Create Your First Dashboard

### 📍 Step 1: Open Grafana

1. Open your web browser (Chrome, Firefox, Edge, etc.)
2. Type this URL in the address bar:
   ```
   http://localhost:3000
   ```
3. Press Enter

### 🔐 Step 2: Login

You'll see a login page with two fields:

```
Email or username: [        ]
Password:          [        ]
                   [ Log in ]
```

**Enter these credentials:**
- **Username:** `admin`
- **Password:** `admin`

Click the **"Log in"** button.

> 💡 **Note:** You may see a prompt to change your password. You can click **"Skip"** at the bottom if you want to do this later.

### 🏠 Step 3: Understand the Grafana Home Screen

After logging in, you'll see the Grafana home page. Here's what you'll see:

**Left Sidebar (Dark Panel):**
```
☰  Menu
🏠 Home
🔍 Search
+  Create (Plus Icon) ← WE'LL USE THIS!
📊 Dashboards
⭐ Starred
📁 Explore
🔔 Alerting
⚙️  Configuration
```

### ➕ Step 4: Create a New Dashboard

1. **Look at the left sidebar** (the dark panel on the left side)
2. **Find the "+" (Plus) icon** - it's usually the 3rd or 4th item down
3. **Click on the "+" icon**
4. A menu will appear with these options:
   ```
   + Create
   ├─ Dashboard
   ├─ Folder
   ├─ Import
   └─ Alert rule
   ```
5. **Click on "Dashboard"**

### 📊 Step 5: You're Now on a Blank Dashboard!

You'll see a new empty dashboard with:
- A header bar at the top showing "New dashboard"
- A blue button that says **"+ Add visualization"**
- Some controls in the top-right corner (Save, Settings, etc.)

**Click the blue "Add visualization" button**

### 🔌 Step 6: Select Data Source

You'll see a screen asking "Select data source":

```
Select data source
┌─────────────────────────────────────┐
│  🔍 Search                          │
├─────────────────────────────────────┤
│  📊 Prometheus                      │  ← CLICK HERE!
│  📊 -- Grafana --                   │
├─────────────────────────────────────┘
```

**Click on "Prometheus"**

### ✨ Step 7: You're Now in the Panel Editor!

This is where you'll create your visualization. The screen has:

**Top Section:** Preview of your chart (empty for now)
**Bottom Section:** Query editor where you'll enter the metric query

Look for a section that says:
```
Query    Transform    Alert
┌────────────────────────────────────────┐
│ Metric: [                            ] │ ← THIS IS WHERE YOU TYPE!
└────────────────────────────────────────┘
```

### 📝 Step 8: Create Your First Panel - Total Requests

1. **Find the "Metric" or "Query" text box** (it might say "Enter a PromQL query")
2. **Click inside the text box**
3. **Type this EXACTLY:**
   ```
   sum(http_request_total)
   ```
4. **Press Enter** or click away from the box

**You should see a number or chart appear!** 🎉

### 🎨 Step 9: Customize the Panel

On the right side of the screen, you'll see panel options:

1. **Find "Panel options"** section
2. **Look for "Title"** field
3. **Type:** `Total HTTP Requests`

**To change visualization type:**
1. Look for "Visualizations" or chart type icons at the top
2. You might see: Line, Bar, Stat, Gauge, etc.
3. **Click "Stat"** for a big number display

### 💾 Step 10: Save Your Panel

1. **Look at the top-right corner**
2. **Click the blue "Apply"** button
3. You'll return to the dashboard view with your first panel!

### 🔄 Step 11: Add More Panels

To add another panel:

1. **Look for "Add" button** at the top of the dashboard
2. **Click "Add" → "Visualization"**
3. Select **"Prometheus"** again
4. Enter a new query (see suggestions below)

### 📊 Suggested Panels to Add

#### Panel 2: Request Rate (Requests per Second)

**Query:**
```
rate(http_request_total[1m])
```
**Title:** `Request Rate (req/s)`
**Visualization:** Time series (Line chart)

#### Panel 3: Response Time

**Query:**
```
histogram_quantile(0.95, rate(http_request_duration_seconds_bucket[1m]))
```
**Title:** `Response Time (95th percentile)`
**Visualization:** Time series (Line chart)

#### Panel 4: Batch Size

**Query:**
```
batch_request_size
```
**Title:** `Current Batch Size`
**Visualization:** Gauge

### 💾 Step 12: Save Your Dashboard

1. **Look at the top-right corner** of the dashboard
2. **Click the "Save" icon** (💾 floppy disk) or "Save dashboard" button
3. A dialog will appear:
   ```
   ┌─────────────────────────────────────┐
   │ Save dashboard                       │
   ├─────────────────────────────────────┤
   │ Dashboard name:                      │
   │ [My HTTP Metrics Dashboard        ] │
   │                                      │
   │ Folder: [ General ▼ ]               │
   │                                      │
   │        [ Cancel ]  [ Save ]          │
   └─────────────────────────────────────┘
   ```
4. **Type a name:** e.g., "My HTTP Metrics Dashboard"
5. **Click "Save"**

### ⚙️ Bonus: Enable Auto-Refresh

To see live updates:

1. **Look at the top-right corner** of the dashboard
2. **Find the refresh icon** (🔄) or time range selector
3. **Click the dropdown** next to the time range
4. **Select "5s" or "10s"** under "Refresh every"

Now your dashboard will update automatically every 5-10 seconds!

### 🎯 Finding Your Dashboard Later

Next time you log in:

1. **Click "Dashboards"** in the left sidebar (📊 icon)
2. You'll see a list of all dashboards
3. **Click on your dashboard name** to open it

---

## 🆘 Common Issues & Solutions

### ❌ "No data" showing in panel

**Solutions:**
1. Make sure the traffic generator is running:
   ```powershell
   python .\continuous_traffic.py
   ```
2. Wait 10-15 seconds for data to appear
3. Check the time range at the top-right (change to "Last 5 minutes")

### ❌ Can't find the "+" icon

**Solution:**
- The "+" might be labeled as "Create" or have a "New" button
- Look for a menu that says "New dashboard" or "Create dashboard"
- You can also go to: Home → Dashboards → New dashboard

### ❌ Query returns error

**Solution:**
- Make sure you typed the query exactly as shown
- Queries are case-sensitive
- Check for typos

### ❌ Panel is empty but no error

**Solutions:**
1. Change time range to "Last 15 minutes" or "Last 1 hour"
2. Make sure Prometheus is running: http://localhost:9091
3. Verify traffic generator is creating requests

---

## 📚 Quick Reference

### Where Things Are Located

| What | Where |
|------|-------|
| Create new dashboard | Left sidebar → "+" icon → Dashboard |
| Add panel to existing dashboard | Top of dashboard → "Add" → Visualization |
| Edit existing panel | Click panel title → "Edit" |
| Save dashboard | Top-right → Save icon (💾) |
| Change time range | Top-right → Time picker |
| Enable auto-refresh | Top-right → Refresh dropdown |
| View all dashboards | Left sidebar → Dashboards icon |
| Go back to home | Left sidebar → Home icon |

### Essential Queries for Our Project

```promql
# Total requests
sum(http_request_total)

# Request rate
rate(http_request_total[1m])

# Response time (95th percentile)
histogram_quantile(0.95, rate(http_request_duration_seconds_bucket[1m]))

# Response time (median/50th percentile)
histogram_quantile(0.50, rate(http_request_duration_seconds_bucket[1m]))

# Batch size
batch_request_size

# Active requests
active_requests

# Success rate percentage
sum(rate(http_request_total{status="success"}[1m])) / sum(rate(http_request_total[1m])) * 100
```

---

## 🎓 Next Steps

Once you're comfortable with the basics:

1. ✅ Try different visualization types (Bar, Gauge, Table)
2. ✅ Organize panels in a grid layout
3. ✅ Add multiple queries to one panel
4. ✅ Set up alerts for high response times
5. ✅ Create multiple dashboards for different views

---

**You're ready to create your first Grafana dashboard! 🚀**

If you get stuck at any point, refer back to this guide or check the `GRAFANA_DASHBOARD_GUIDE.md` for more advanced topics.
