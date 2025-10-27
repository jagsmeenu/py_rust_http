# 🎯 Grafana Dashboard - EXACT Steps with Descriptions

## Where is Everything? Let me show you!

---

## 🔐 Step 1: Login Screen

Go to **http://localhost:3000**

You'll see a login form in the center:
- Type `admin` in the top box (username)
- Type `admin` in the bottom box (password)  
- Click the blue "Log in" button

---

## 🏠 Step 2: After Login - Home Page

You'll see the Grafana interface with:

**LEFT SIDE:** A dark vertical sidebar with icons:
- ☰ (three horizontal lines at top)
- 🏠 Home
- 🔍 Search
- ➕ or 📊 (This is what we need!)
- And more icons below...

**RIGHT SIDE:** Main content area (probably shows "Welcome to Grafana")

---

## ➕ Step 3: Find the Create Button

Look at the **LEFT SIDEBAR** and find one of these:

### Option A: The "+" Icon
- Look for a **"+"** (plus sign) icon
- Usually the 4th or 5th icon from the top
- **Click it**
- A menu will pop out showing: "Dashboard", "Folder", "Import"
- **Click "Dashboard"**

### Option B: The Dashboards Icon  
- Look for **"Dashboards"** or 📊 icon
- **Click it**
- You'll see a button that says **"New"** or **"Create Dashboard"**
- **Click it**

---

## 📊 Step 4: You're Now on a Blank Dashboard!

You should see:

```
┌─────────────────────────────────────────────────────┐
│  New dashboard        [Save] [Settings] [Add] ▼     │
├─────────────────────────────────────────────────────┤
│                                                      │
│                                                      │
│              Empty Dashboard                         │
│                                                      │
│         [ + Add visualization ]                      │
│                                                      │
│                                                      │
└─────────────────────────────────────────────────────┘
```

**What to do:**
- You'll see a big blue button in the middle: **"+ Add visualization"**
- **Click it!**

---

## 🔌 Step 5: Select Data Source

A popup or new screen appears asking **"Select data source"**:

```
┌─────────────────────────────────┐
│  Select data source             │
├─────────────────────────────────┤
│  🔍 Search                      │
│                                  │
│  📊 Prometheus                  │  ← Click this!
│  📊 -- Grafana --               │
│  📊 TestData                    │
└─────────────────────────────────┘
```

**Click on "Prometheus"**

---

## 🎨 Step 6: The Panel Editor Screen

**THIS IS THE MOST IMPORTANT SCREEN!**

The screen is divided into sections:

```
┌────────────────────────────────────────────────────────────┐
│ [< Back] Panel Title: Panel Title    [Apply] [Discard]    │  ← Top bar
├────────────────────────────────────────────────────────────┤
│                                                             │
│  📈 PREVIEW AREA (Graph will appear here)                  │
│                                                             │
│                                                             │
├────────────────────────────────────────────────────────────┤
│ Query   Transform   Alert                                  │  ← Tabs
├────────────────────────────────────────────────────────────┤
│                                                             │
│  THIS IS THE QUERY BOX SECTION ⬇️                          │
│                                                             │
│  ┌──────────────────────────────────────────────────────┐ │
│  │ Code   Builder                                       │ │
│  ├──────────────────────────────────────────────────────┤ │
│  │                                                       │ │
│  │ [                                                   ] │ │  ← TYPE HERE!
│  │                                                       │ │
│  │ Metric: select metric                                │ │
│  │                                                       │ │
│  └──────────────────────────────────────────────────────┘ │
│                                                             │
│  Options: + Add query   + Add expression                   │
│                                                             │
└────────────────────────────────────────────────────────────┘
```

---

## 📝 Step 7: EXACTLY Where to Type

Look at the **BOTTOM HALF** of the screen (below the graph preview).

You'll see:
1. **Tabs:** "Query", "Transform", "Alert" (make sure "Query" is selected)
2. **A section with "Code" and "Builder" buttons** at the top
3. **A TEXT BOX** - This is where you type!

The text box might show:
- A placeholder like "Enter a PromQL query..."
- Or just an empty box
- Or "Metric: select metric"

### 🎯 Click inside that text box and type:
```
rate(http_request_total[1m])
```

---

## ✅ Step 8: What Happens Next

As soon as you type the query:
1. **The graph preview at the TOP will update**
2. **You should see a LINE GRAPH appear!** 🎉
3. The graph will show request rate data

If you don't see a graph:
- Make sure you typed it correctly (no spaces at start/end)
- Wait 2-3 seconds
- Check the time range (top-right corner) - set it to "Last 15 minutes"

---

## 🏷️ Step 9: Add a Title

On the **RIGHT SIDE** of the screen, you'll see a panel with options:

Look for:
- **"Panel options"** section
- **"Title"** field
- Type: `Request Rate`

---

## 💾 Step 10: Save the Panel

At the **TOP-RIGHT** corner:
- Find the blue **"Apply"** button
- **Click it**

You'll be taken back to your dashboard with your first panel! 🎉

---

## 🔄 Step 11: Add More Panels

To add another panel:
1. Look at the **TOP** of your dashboard
2. Find **"Add"** button or **"+"** icon
3. **Click it**
4. Select **"Visualization"**
5. Choose **"Prometheus"** again
6. Repeat steps 7-10 with a different query!

---

## 🎯 More Queries to Try

### Query 2: Total Requests (Big Number)
```
sum(http_request_total)
```
**Visualization type:** Change to "Stat" (shows a big number)

### Query 3: Response Time
```
histogram_quantile(0.95, rate(http_request_duration_seconds_bucket[1m]))
```
**Title:** Response Time (p95)

### Query 4: Batch Size
```
batch_request_size
```
**Title:** Batch Size

---

## 🆘 Still Can't Find It?

### The query box might look different depending on Grafana version:

**Version A (Most common):**
- Large text area with "Enter a PromQL query" placeholder
- Located below the graph preview
- Under the "Query" tab

**Version B (Older):**
- A field labeled "Metric"
- Click it and start typing
- It might auto-complete

**Version C (Query Builder):**
- You might see "Builder" and "Code" tabs
- Make sure **"Code"** is selected
- Then you'll see the text box

---

## 📸 What Each Screen Looks Like

### When Creating Dashboard:
- Empty screen with big "+ Add visualization" button

### When Selecting Data Source:
- List of data sources with Prometheus at the top

### When in Panel Editor:
- **Top half:** Graph preview (empty at first)
- **Bottom half:** Query editor with text box

---

## 💡 Pro Tip

If you're stuck:
1. Press **F12** to open browser developer tools
2. Take a screenshot and I can help identify where the query box is!

Or look for these keywords on screen:
- "Query"
- "Metric"
- "PromQL"
- "Enter a query"

The query box is ALWAYS below the graph preview area!

---

## ✅ Success Indicators

You know you're in the right place when:
- ✅ You see "Query" tab selected
- ✅ There's a text area/box below the graph
- ✅ When you type, the graph above updates
- ✅ You can see "Apply" button at top-right

---

**Need more help? Let me know which screen you're on and I'll guide you from there!** 🚀
