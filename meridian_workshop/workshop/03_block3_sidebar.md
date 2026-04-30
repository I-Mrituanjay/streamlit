# Block 3: Sidebar Filters

## What we are building

We are adding three interactive dropdown filters — Year, Region, and Category — to the left-hand sidebar. When a manager changes any filter, every chart and KPI on the page updates automatically to show only the matching data.

## Why this matters

This is the equivalent of applying multiple filters simultaneously in an Excel pivot table — except here it is live, visual, and requires no manual refresh. This is the core interactivity that makes a dashboard more powerful than a static report.

## What to type

```python
# === BLOCK 3: Sidebar Filters ===

st.sidebar.header("Filters")
st.sidebar.markdown("Use these filters to slice the data by year, region, or product category.")

# Year filter
all_years = sorted(df["Year"].unique().tolist())
selected_years = st.sidebar.multiselect(
    "Select Year(s)",
    options=all_years,
    default=all_years,
)

# Region filter
all_regions = sorted(df["Region"].unique().tolist())
selected_regions = st.sidebar.multiselect(
    "Select Region(s)",
    options=all_regions,
    default=all_regions,
)

# Category filter
all_categories = sorted(df["Category"].unique().tolist())
selected_categories = st.sidebar.multiselect(
    "Select Category(s)",
    options=all_categories,
    default=all_categories,
)

# Apply all three filters to produce one clean filtered dataframe.
filtered_df = df[
    df["Year"].isin(selected_years) &
    df["Region"].isin(selected_regions) &
    df["Category"].isin(selected_categories)
]

# Show a warning if the filter returns no rows.
if filtered_df.empty:
    st.warning("No data matches your current filter selection. Please adjust the sidebar filters.")
    st.stop()
```

## What each line does

- **`st.sidebar.header("Filters")`** — Adds a bold "Filters" heading inside the left sidebar panel.
- **`df["Year"].unique().tolist()`** — Extracts every unique year value from the dataset (2022, 2023, 2024) and converts it into a plain list.
- **`sorted(...)`** — Puts the years in ascending order so they appear as 2022, 2023, 2024 rather than randomly.
- **`st.sidebar.multiselect(...)`** — Creates a multi-select dropdown in the sidebar. The manager can tick or untick any combination of options. `options=` sets what's available; `default=` sets what's pre-selected.
- **`selected_years`** — A variable that always holds exactly what the manager currently has selected in the Year filter. Same idea for `selected_regions` and `selected_categories`.
- **`filtered_df = df[...]`** — Creates a new, smaller table containing only the rows that match all three filters simultaneously. The `&` symbol means "AND" — all three conditions must be true.
- **`df["Year"].isin(selected_years)`** — Checks each row: is this row's Year in the list of years the manager selected? Returns True or False for every row.
- **`if filtered_df.empty:`** — If the manager accidentally deselects everything, this shows a friendly message instead of a crash.
- **`st.stop()`** — Stops the rest of the page from running when there is no data to display.

## What you should see

A left-hand sidebar with three multi-select dropdowns labelled Year(s), Region(s), and Category(s). All options are pre-selected. Try deselecting "East" from the Region filter — the page should still load (the warning only appears if you deselect everything). The KPIs and charts (which we build next) will change when you change these filters.

## Facilitator note

This block generates the most questions because `isin()` and the `&` chaining look unfamiliar. The best analogy: `df["Year"].isin(selected_years)` is exactly like typing `=EXACT(A2, {"2022","2023"})` in Excel to check if a cell matches any value in a list. The `&` is just Excel's AND() applied to entire columns at once. Also watch out for **indentation errors** — if someone accidentally indents the `if filtered_df.empty:` block, Python will give a confusing error.
