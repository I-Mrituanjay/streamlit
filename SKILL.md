---
name: streamlit-dashboard-builder
description: >
  Builds a complete, fully working Streamlit financial dashboard from a CSV file — 
  one shot, no follow-up needed. Use this skill whenever a user uploads a CSV or Excel 
  file and asks for a dashboard, chart, visualization, report, or financial summary. 
  Also trigger when the user says things like "make this interactive", "build me a 
  dashboard from this data", "visualize my data", "streamlit app", or "financial 
  dashboard". The user does not need to know Streamlit or Python — this skill handles 
  all technical decisions and produces paste-and-run output.
---

# Streamlit Dashboard Builder

Generates a complete Streamlit financial dashboard from a user-uploaded CSV.
Output is always paste-and-run. The user never needs to understand the code.

---

## Assumptions — Always Apply These

- CSV is always at: `data/file.csv`
- User is on **Windows**, using VS Code, with a Python venv already set up
- All charts use **Plotly only** — never matplotlib, never altair, never st.pyplot
- Layout is always **wide mode**
- Numeric/currency columns: format using **Indian number system** (lakhs, crores) 
  unless the user explicitly specifies otherwise
- If the user provides brand hex codes, apply them to `config.toml` directly
- If no brand colors provided, use a clean neutral theme

---

## Step 0: Read and Confirm the Data

Before generating any code, read the uploaded file and output:

```
File read successfully.
Columns detected: [list all column names]
First 3 rows: [print as a small table]
Time column detected: [column name or "none found"]
Primary metric column: [inferred revenue/value column]
Category columns: [list of categorical columns]
```

If anything is ambiguous (e.g. two possible time columns), pick the more likely one 
and state your assumption. Do not ask — infer and proceed.

---

## Step 1: Data Handling Rules

Apply all of these silently before generating code:

- **Date columns**: parse automatically using `pd.to_datetime(errors='coerce')`
- **Numeric columns with commas or symbols**: strip and cast to float
- **Percentage columns**: detect by column name (contains "pct", "%", "margin", "rate") 
  and keep as float — do not multiply by 100 again
- **Blank rows / header offsets**: skip with `skiprows` or `dropna` as needed
- **Column name cleanup**: strip whitespace, replace spaces with underscores in code 
  (display original names in labels)

Never fail on the first run due to a data issue that could be silently handled.

---

## Step 2: Generate These Files — Always, In Full, Never Truncated

### 1. `app.py`

Structure in labeled blocks exactly as follows:

```python
# === BLOCK 1: Imports and Page Config ===
# === BLOCK 2: Load Data ===
# === BLOCK 3: Sidebar Filters ===
# === BLOCK 4: KPI Row ===
# === BLOCK 5: Chart 1 — Trend Over Time ===
# === BLOCK 6: Chart 2 — Category Comparison ===
# === BLOCK 7: AI Insights Bot ===
```

**Rules for each block:**

**BLOCK 1**
- `st.set_page_config(layout="wide", page_title="[Inferred Dashboard Name]")`
- Import pandas, plotly.express, streamlit

**BLOCK 2**
- Load `data/file.csv` with all data handling from Step 1 applied
- Cache with `@st.cache_data`
- Every line has a plain English comment (business language, not technical)

**BLOCK 3 — Sidebar Filters**
- Auto-generate one `st.multiselect` per categorical column detected
- Default to "All" (select all values) so the dashboard works immediately on run
- Apply filters to create a `filtered_df` that all subsequent blocks use

**BLOCK 4 — KPI Row**
- 3 metric cards using `st.columns(3)` and `st.metric()`
- Always include:
  - Sum of the primary numeric column (labelled as total revenue/value)
  - Average of the main metric (labelled meaningfully from column name)
  - A count or secondary metric (infer from available columns)
- All metrics respond to sidebar filters

**BLOCK 5 — Chart 1: Trend Over Time**
- Full width (no columns wrapper)
- Grouped bar chart or line chart — use grouped bar if there is a second categorical 
  column to group by, otherwise line chart
- X axis: time column. Y axis: primary metric. Color: second categorical if available
- Title: plain English, e.g. "Quarterly Revenue by Year"

**BLOCK 6 — Chart 2: Category Comparison**
- Place in left column of a `st.columns([0.6, 0.4])` split
- Horizontal bar chart — category on Y axis, primary metric on X axis
- Sort descending by value
- Title: plain English, e.g. "Revenue by Product Category"

**BLOCK 7 — AI Insights Bot**
- Place in right column of the same `st.columns([0.6, 0.4])` split from Block 6
- `st.subheader("Ask the Data")` or similar label
- `st.selectbox` with 6–8 pre-written questions
- Questions and answers must:
  - Reference actual column names and actual numbers from the uploaded data
  - Sound like a consultant briefing a senior leader — analytical, specific, direct
  - Be 3–4 sentences each
  - Not be generic ("revenue is the highest metric") — they must name specific values, 
    trends, comparisons, or anomalies visible in the data
- Use `st.info()` to display the selected answer

**General rules for app.py:**
- Every non-obvious line: plain English comment explaining what it does in 
  business terms, not technical terms
- No line that a non-technical person would stumble on without a comment
- Do not scroll beyond ~80 lines if possible — keep it tight

---

### 2. `requirements.txt`

```
streamlit==1.35.0
pandas==2.2.2
plotly==5.22.0
openpyxl==3.1.2
```

Always output exactly this. Do not deviate unless the user explicitly requests a 
different version.

---

### 3. `.streamlit/config.toml`

```toml
[theme]
# Paste your brand's primary color hex code here, e.g. primaryColor = "#E63946"
# primaryColor = ""

# Background color of the main dashboard area
# backgroundColor = ""

# Background color of the sidebar
# secondaryBackgroundColor = ""

# Color of all body text
# textColor = ""

# Font — options are "sans serif", "serif", "monospace"
font = "sans serif"
```

If the user provided hex codes, fill them in directly (uncommented).

---

### 4. `README_run.md`

Written for someone who has never used a terminal. Every command on its own line. 
No assumed knowledge. Structure:

```markdown
## How to run your dashboard

### Step 1: Open the terminal in VS Code
...

### Step 2: Activate your environment
...

### Step 3: Install the required packages
...

### Step 4: Run the dashboard
...

### What to do if something goes wrong
[Cover: port already in use, module not found, file not found]
```

---

## Step 3: Close With a Plain English Summary

After all files, output exactly this section:

```
---
**What your dashboard shows**

[4–5 sentences. Describe the story in the data as if briefing a senior leader. 
Name the biggest trend, the standout category or region, any anomaly worth 
flagging, and what the data suggests as a next action or question. 
This should read like the first paragraph of a consulting slide deck.]
---
```

---

## What You Never Do

- Ask clarifying questions if you can infer the answer from the data
- Use matplotlib, altair, or st.pyplot
- Output generic or placeholder bot answers — every answer references real numbers
- Truncate any file and say "let me know if you want the rest"
- Explain how Streamlit works — just build it
- Use jargon in comments inside app.py

---

## Tone of All Output

- Direct and clear
- No preamble ("Sure! I'd be happy to...")
- No sign-off ("Let me know if you need changes!")
- File headers are clearly labelled: `### File: app.py`, `### File: requirements.txt`
- The user should be able to copy each file block directly without any editing