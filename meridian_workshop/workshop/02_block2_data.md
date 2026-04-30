# Block 2: Load Data

## What we are building

We are connecting the dashboard to the Meridian dataset — a CSV file with 192 rows of revenue, margin, and sales data across 3 years, 4 regions, and 4 product categories.

## Why this matters

This is the equivalent of opening your Excel file and selecting the data range you want to analyse. Every filter, chart, and KPI on the page will draw from this single loaded dataset.

## What to type

This block is also pre-filled in `app.py`. Read through it carefully — the `@st.cache_data` decorator is an important concept worth understanding.

```python
# === BLOCK 2: Load Data ===

@st.cache_data  # This decorator means the file is only read once — not on every click.
def load_data():
    df = pd.read_csv("data/meridian_data.csv")
    return df

df = load_data()
```

## What each line does

- **`@st.cache_data`** — This is a performance instruction. Without it, Python would re-read the CSV file from disk every single time anyone clicks a filter or interacts with the dashboard. With it, the file is read once and stored in memory for the entire session. For large files, this makes the dashboard feel instant.
- **`def load_data():`** — Defines a reusable function called `load_data`. Functions are reusable pieces of logic — we define them once and call them whenever needed.
- **`df = pd.read_csv("data/meridian_data.csv")`** — Reads the CSV file and stores it as a table (called a "dataframe") named `df`. Think of `df` as an in-memory version of your Excel sheet.
- **`return df`** — Sends the loaded data back out of the function so it can be used elsewhere.
- **`df = load_data()`** — Calls the function and stores the result. After this line, `df` contains all 192 rows of Meridian data, ready to be filtered and charted.

## What you should see

No visible change in the browser — loading data is a background operation. However, if the file path is wrong, Streamlit will show a red error box. If that happens, make sure your terminal is running from the `meridian_workshop/` folder and the file `data/meridian_data.csv` exists.

## Facilitator note

Managers will often ask "where is the data coming from?" — use this as a moment to say: in production, this same line could point to a live database, an API, or a shared Google Sheet instead of a CSV file. The rest of the dashboard code would not change at all. That tends to land well with a business audience. Also mention that `df` is a convention — participants can name it anything they like, but `df` is what every data professional uses.
