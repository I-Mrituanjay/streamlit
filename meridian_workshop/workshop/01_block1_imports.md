# Block 1: Imports and Page Config

## What we are building

We are telling Python which tools we need for the session, and configuring how the browser tab and page layout will look. This is the foundation that every other block will be built on.

## Why this matters

This is the equivalent of opening a new Excel workbook and choosing whether to use portrait or landscape layout before you start entering data. You do it once at the top, and it applies to everything below.

## What to type

Open `app.py` in your editor. The first two blocks are already filled in — read through them and make sure you understand the comments.

```python
# === BLOCK 1: Imports and Page Config ===

import streamlit as st
import pandas as pd
import plotly.express as px

# This line configures the browser tab title and switches the layout to full-width.
st.set_page_config(
    page_title="Meridian Performance Dashboard",
    layout="wide",
    page_icon="📊",
)

# This is the big heading shown at the top of the dashboard.
st.title("📊 Meridian Consumer Goods — Performance Dashboard")
st.caption("3-Year Financial Review · 2022 – 2024 · All figures in INR Lakhs")
```

## What each line does

- **`import streamlit as st`** — Loads the Streamlit library, which is the tool that turns Python code into a web app. We nickname it `st` so we don't have to type "streamlit" every time.
- **`import pandas as pd`** — Loads Pandas, the tool that reads and manipulates our CSV data file. We nickname it `pd`.
- **`import plotly.express as px`** — Loads Plotly, the charting library that creates interactive, professional-looking graphs. Nickname: `px`.
- **`st.set_page_config(...)`** — Configures global page settings before anything is displayed. `layout="wide"` removes the narrow margins so charts use the full screen.
- **`page_title=`** — Sets the text shown in the browser tab at the top.
- **`page_icon=`** — Sets the small icon (emoji) next to the tab title.
- **`st.title(...)`** — Displays the large heading at the top of the page.
- **`st.caption(...)`** — Displays smaller grey subtitle text below the title.

## What you should see

After saving the file and running `streamlit run app.py`, your browser should show a wide-layout page with the title "📊 Meridian Consumer Goods — Performance Dashboard" and a grey caption line below it. The page will otherwise be blank — we add the content in the next blocks.

## Facilitator note

The most common issue at this block is forgetting to save the file before checking the browser. Remind participants: **Ctrl+S to save, then the browser auto-refreshes**. Also confirm everyone's terminal is showing the Streamlit server running (they should see a URL like `http://localhost:8501`). If someone gets a `ModuleNotFoundError`, their virtual environment is not activated — walk them through reactivating it with the command in README.md.
