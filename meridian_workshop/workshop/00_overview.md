# Meridian Performance Dashboard — Workshop Overview

## What we are building today

A live, interactive business dashboard for Meridian Consumer Goods Ltd. that shows three years of financial performance across four product categories and four regions — with filters, charts, and a built-in AI insights panel.

By the end of this 45-minute session, you will have built and run a fully working web app entirely from scratch using real data. No prior coding experience required.

---

## The story in the data

| Signal | What the data shows |
|---|---|
| 🔴 Struggling category | Ready-to-Eat: declining margins, flat revenue |
| 🟢 Breakout performer | Beverages: ~38% revenue growth 2022→2024, expanding margins |
| 🟡 Underperforming region | East: ~40–45% of North's revenue, slowest recovery |
| 📈 Company trajectory | Dip in 2023, strong recovery in 2024 |

---

## File structure

```
meridian_workshop/
├── app.py               ← The file YOU will build today
├── app_final.py         ← The complete reference version (catch-up file)
├── data/
│   └── meridian_data.csv
├── .streamlit/
│   └── config.toml      ← Theme settings
├── requirements.txt
└── workshop/
    ├── 00_overview.md   ← This file
    ├── 01_block1_imports.md
    ├── 02_block2_data.md
    ├── 03_block3_sidebar.md
    ├── 04_block4_kpis.md
    ├── 05_block5_chart1.md
    ├── 06_block6_chart2.md
    ├── 07_block7_bot.md
    ├── 08_theming_optional.md
    └── facilitator_guide.md
```

---

## What you will learn

- How to load a business dataset into a web app with a single line of code
- How to add interactive filters that update every chart simultaneously
- How to display KPI summary cards — the same way Bloomberg and Tableau do it
- How to build Plotly bar charts with professional styling
- How to wire up a simple "AI bot" using a dropdown and a lookup table

---

## The blocks at a glance

| Block | What it builds | Time |
|---|---|---|
| 1 | Imports + Page setup | 3 min |
| 2 | Load data from CSV | 3 min |
| 3 | Sidebar filters | 8 min |
| 4 | KPI metric cards | 6 min |
| 5 | Revenue trend chart | 8 min |
| 6 | Category comparison chart | 7 min |
| 7 | AI Insights Bot | 7 min |
| *(Optional)* 8 | Brand theming | 3 min |

---

## Ground rules

- **Type the code yourself** — muscle memory matters, even for a 45-minute workshop.
- **If you fall behind**, open `app_final.py` and copy the block you missed. Then catch up.
- **If the app crashes**, the error message in the terminal tells you exactly which line failed. Read it — it is almost always a typo or indentation issue.
- **Save your file** before switching back to the browser. Streamlit auto-refreshes on save.
