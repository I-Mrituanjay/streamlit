# Facilitator Guide — Meridian Dashboard Workshop
## 45-Minute Live Code-Along

---

## Before the Session — Setup Checklist

- [ ] Test your own environment: `streamlit run app.py` works with no errors
- [ ] Projector shows `app_final.py` running — confirm it is visible from the back of the room
- [ ] Each participant has Python installed and has completed the README setup steps
- [ ] Share the `meridian_workshop/` folder via USB, shared drive, or email in advance
- [ ] Have `app_final.py` open in a second editor tab as your catch-up reference
- [ ] Disable screen sleep on your laptop (you will be pausing frequently)

---

## Run Sheet — Minute by Minute

### 0:00 – 0:05 | Opening (5 min)

**Say:** "Today we are going to build a live dashboard from scratch — no PowerPoint, no Excel, no pre-built tool. By the end of the next 45 minutes you will have written a working web app that responds to filters, shows charts, and answers business questions."

"The data is fictional — Meridian Consumer Goods — but the patterns in it are real business patterns. Beverages is booming, Ready-to-Eat is struggling, the East region is underperforming, and the whole company dipped in 2023 and recovered in 2024. We will see all of that emerge from the code."

"Two rules: type the code yourself, and if you fall behind, open `app_final.py` and copy the block you missed. There is no shame in that — the goal is to see the whole dashboard work, not to be the fastest typist."

Walk participants through the folder structure (`00_overview.md`). Make sure everyone can run `streamlit run app.py` and sees the page title in their browser.

---

### 0:05 – 0:08 | Block 1: Imports and Page Config (3 min)

**Say:** "Block 1 is pre-filled — you do not type it. Read through the comments with me."

Read through the imports and `set_page_config()` call aloud. Explain that `import streamlit as st` is like "turning on the dashboard engine." Confirm everyone can see the page title in their browser after saving.

**Watch for:** `ModuleNotFoundError` — means the virtual environment is not activated. Run `venv\Scripts\activate` in the terminal and then re-run `streamlit run app.py`.

---

### 0:08 – 0:11 | Block 2: Load Data (3 min)

**Say:** "Block 2 is also pre-filled. The key concept here is `@st.cache_data` — it is a performance trick that means Python reads the file once and remembers it for the whole session, rather than re-reading it every time you click something."

"After this block, our data is loaded. 192 rows, 8 columns, 3 years of Meridian data."

Ask: "What other data sources could we connect here instead of a CSV?" (Expected answers: Excel file, Google Sheets, live database — confirm all of these are possible with one line change.)

---

### 0:11 – 0:19 | Block 3: Sidebar Filters (8 min)

**Say:** "Now we start building. Block 3 creates the three filter dropdowns on the left side. This is the equivalent of applying filters in an Excel pivot table — except when you change a filter here, every chart and number on the page updates automatically."

Type the year filter live. Pause after `st.sidebar.multiselect()` appears in the browser. Ask participants to deselect 2023 and observe nothing breaking (the filtered data still flows through).

Type the region and category filters. Then type the `filtered_df` line — explain the `isin()` and `&` operators using the Excel MATCH analogy from the block guide.

**Watch for:** Indentation errors on the `if filtered_df.empty:` block. Python is strict — the `if` must be at the left margin (zero indentation relative to the block).

**Likely question:** "Can we add a Search box instead of a multiselect?" — Answer: Yes, `st.sidebar.text_input()` and then filter by `.str.contains()`. Out of scope today but a 2-minute addition after the session.

---

### 0:19 – 0:25 | Block 4: KPI Row (6 min)

**Say:** "Now we add the headline numbers — the three big metrics at the top. Think of these as your management summary: total revenue, average margin, and total units sold — all calculated live from whatever the filters say."

Type `st.columns(3)` and explain the three-column layout. Type each `.metric()` call and explain the f-string formatting. After all three KPIs appear, demonstrate the live update: change the Year filter to 2023 only and watch all three numbers drop.

**Say:** "Notice we did not manually recalculate anything. The code automatically recomputes every number based on `filtered_df` — which reflects the current filter state."

**Bonus tip to mention (don't implement):** `st.metric()` has a `delta=` parameter that adds a green/red arrow showing change vs a comparison period. Very easy to add after the session.

---

### 0:25 – 0:33 | Block 5: Chart 1 — Revenue Trend (8 min)

**Say:** "Now the main chart — the one that tells the whole company story in one picture. We are building a grouped bar chart: four quarter clusters, three bars per cluster, one bar per year. When it's done, you will be able to see the 2023 dip and the 2024 recovery at a glance."

Type the `groupby()` call and explain it as a pivot table. Type the `pd.Categorical()` block and acknowledge it looks complex — "this just forces Q1-Q4 to appear in the right order, not alphabetically."

Type the `px.bar()` call with all parameters. When the chart appears, pause for reaction.

**Live demo moment:** Filter to "Beverages only" — the 2024 bars should tower over 2022. Then filter to "Ready_to_Eat only" — flat and depressing. Say: "Same chart, same code. The data tells different stories for different categories."

**Watch for:** Missing closing parenthesis on `px.bar()` — Python will show `SyntaxError: unexpected EOF while parsing`. Count brackets together if this happens.

---

### 0:33 – 0:40 | Block 6: Chart 2 — Category Comparison (7 min)

**Say:** "Now we split the bottom of the screen in two: a horizontal bar chart on the left ranking all four categories by revenue, and our AI bot on the right. We'll do the chart first, then wire up the bot."

Type the `st.columns([0.6, 0.4])` line and explain the 60/40 split. Type the `with col_chart:` block. When the horizontal bar appears, point out: "Beverages is clearly the longest bar. Ready-to-Eat is clearly the shortest. That's the whole portfolio story in one chart."

**Watch for:** Forgetting to indent code under `with col_chart:` — this is the most common error in this block. If the chart appears full-width at the bottom, it means the indentation was wrong.

---

### 0:40 – 0:47 | Block 7: AI Insights Bot (7 min)

**Say:** "The last block. We are building a panel that looks and feels like an AI chatbot — but it works completely offline using a simple lookup table. The answers are pre-written by us, based on what the data actually shows."

Type the `with col_bot:` block. Type the `questions = { ... }` dictionary — participants can copy the full dictionary from the block guide rather than typing each insight. Type the `st.selectbox()` and the `if` statement at the end.

When it works, select "Why is East the weakest region?" in the dropdown while the Region filter is set to "East only" — data and insight visible simultaneously.

**Say:** "The obvious next question is: can we connect this to real AI so it answers *any* question? Yes — and it takes about 10 lines of code using an API. What we built today is the dashboard foundation that any AI layer would sit on top of."

---

### 0:47 – 0:50 | Wrap-Up / Optional Theming (3 min)

If time allows, open `.streamlit/config.toml` on the projector. Change `primaryColor` to `"#E53935"` (red), save, and let the live refresh happen. Change it back to teal. Say: "This is how you apply your company's brand colors — one file, no code changes."

**Closing remarks:** "You have just built a production-quality business dashboard from scratch. The same technique scales to live databases, API data sources, and real AI models. What you learned today is the foundation."

---

## The 8 Bot Questions — Reference List

| # | Question | Key insight to reinforce verbally |
|---|---|---|
| 1 | Why did revenue dip in 2023? | Cyclical, not structural. 2024 proved the recovery. |
| 2 | What is driving Beverages' strong growth in 2024? | Revenue AND margin both up — premiumisation signal. |
| 3 | Why is East the weakest region consistently? | Distribution gap, not demand gap. Fixable. |
| 4 | Is Ready-to-Eat worth continuing to invest in? | Margins falling while marketing spend rises — danger sign. |
| 5 | Which quarter is consistently the strongest? | Q4 every year — festive demand. Supply chain implications. |
| 6 | How has gross margin trended across the portfolio? | Strip out Ready-to-Eat and the picture is healthy. |
| 7 | Which region-category is the biggest revenue driver? | North Beverages. Concentration risk. |
| 8 | What does the 2024 recovery tell us about the business model? | Core business resilient. Two gaps: RTE and East. |

---

## Three Most Likely Things to Go Wrong on Windows — and How to Fix Them Fast

### Problem 1: `ModuleNotFoundError: No module named 'streamlit'`

**What it means:** The virtual environment is not activated, so Python cannot find the installed packages.

**Fix:** In the terminal, run:
```
venv\Scripts\activate
```
You should see `(venv)` appear at the start of the terminal prompt. Then run `streamlit run app.py` again.

**Prevention:** Remind participants at the start that they must activate the venv every time they open a new terminal window.

---

### Problem 2: `FileNotFoundError: [Errno 2] No such file or directory: 'data/meridian_data.csv'`

**What it means:** Streamlit is running from the wrong folder — not from inside `meridian_workshop/`.

**Fix:** In the terminal, run:
```
cd meridian_workshop
streamlit run app.py
```
The terminal must be inside the `meridian_workshop` folder for the relative file path `data/meridian_data.csv` to work.

**Prevention:** Walk participants through the `cd` command during setup. Show them how to verify their current folder with `cd` (just type it with no arguments — Windows shows the current path).

---

### Problem 3: `IndentationError` or `SyntaxError: unexpected indent`

**What it means:** Python is strict about consistent indentation. A line is either indented with 4 spaces (inside a block) or not indented at all (at the top level). Mixing tabs and spaces, or adding an accidental space, causes this error.

**Fix:** Look at the line number in the error message. In VS Code, select the offending line and use **Edit → Convert Indentation to Spaces** to normalise it. Alternatively, delete the indentation entirely and retype it using the Tab key (VS Code converts tabs to 4 spaces automatically when Python mode is active).

**Prevention:** Tell participants: "Never use the spacebar to indent Python code. Always use the Tab key. VS Code will handle the rest."

---

## If Someone Falls Significantly Behind

1. Tell them to copy the missing block from `app_final.py` — open it in a second editor tab, find the block they missed, and paste it.
2. Once their app is running again, they can go back and type the code they skipped.
3. The goal is that everyone has a working dashboard by minute 47, regardless of how they got there.

---

## After the Session

Share these resources with participants:
- Streamlit documentation: https://docs.streamlit.io
- Plotly Express gallery: https://plotly.com/python/plotly-express/
- Streamlit Community Cloud (free hosting): https://share.streamlit.io

Suggest next steps:
1. Connect to a live data source (replace `pd.read_csv()` with `pd.read_sql()` or a Google Sheets connector)
2. Add a `delta=` parameter to the KPI cards to show year-on-year change
3. Connect the bot to the Claude or OpenAI API for real AI responses
4. Deploy to Streamlit Community Cloud so the dashboard is accessible via a URL without anyone running code locally
