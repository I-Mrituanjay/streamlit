# Block 4: KPI Row

## What we are building

We are adding three "metric cards" at the top of the dashboard — Total Revenue, Average Gross Margin %, and Total Units Sold — each one updating in real time based on whatever the sidebar filters are set to.

## Why this matters

Every management dashboard has a top-line summary row. This is the equivalent of the "total" row at the bottom of your Excel table — except it updates the moment you change a filter, with no manual recalculation needed.

## What to type

```python
# === BLOCK 4: KPI Row ===

st.subheader("Headline Numbers")

kpi1, kpi2, kpi3 = st.columns(3)

total_revenue = filtered_df["Revenue"].sum()
kpi1.metric(
    label="Total Revenue (INR Lakhs)",
    value=f"₹ {total_revenue:,.1f}",
)

avg_margin = filtered_df["Gross_Margin_Pct"].mean()
kpi2.metric(
    label="Avg Gross Margin %",
    value=f"{avg_margin:.1f}%",
)

total_units = filtered_df["Units_Sold"].sum()
kpi3.metric(
    label="Total Units Sold",
    value=f"{total_units:,.0f}",
)

st.divider()
```

## What each line does

- **`st.subheader("Headline Numbers")`** — Adds a medium-sized section heading above the KPI cards.
- **`kpi1, kpi2, kpi3 = st.columns(3)`** — Divides the page into three equal vertical columns. Anything you put inside `kpi1` appears in the left column, `kpi2` in the middle, `kpi3` on the right.
- **`filtered_df["Revenue"].sum()`** — Adds up every number in the Revenue column of the *filtered* dataset. If the Region filter is set to "North only", this will be North-only revenue.
- **`kpi1.metric(label=..., value=...)`** — Displays a large-number card inside column 1. `label` is the title above the number; `value` is the formatted number itself.
- **`f"₹ {total_revenue:,.1f}"`** — Formats the number with a ₹ symbol, commas as thousands separators, and one decimal place. `f"..."` is an f-string — it lets you embed variables directly inside text using curly braces.
- **`filtered_df["Gross_Margin_Pct"].mean()`** — Calculates the arithmetic average of the Gross Margin % column across all filtered rows.
- **`f"{avg_margin:.1f}%"`** — Formats the margin as one decimal place followed by a % sign.
- **`filtered_df["Units_Sold"].sum()`** — Total units sold across the filtered selection.
- **`f"{total_units:,.0f}"`** — Formats units with commas and zero decimal places (whole numbers only).
- **`st.divider()`** — Draws a horizontal line to visually separate the KPI row from the charts below.

## What you should see

Three metric cards side by side, showing total revenue (should be around ₹ 27,000+ Lakhs for the full dataset), average gross margin (around 35%), and total units sold. Change the Year filter to only 2023 — all three numbers should drop to reflect 2023-only data. Change it back and they recover.

## Facilitator note

The `f-string` formatting syntax (`:,.1f`, `:.1f%`) often trips people up. The best way to explain it: the part after the colon is a formatting instruction. `,` means "add comma separators". `.1f` means "show exactly 1 digit after the decimal point". `f` stands for "float" (decimal number). You can show this live by temporarily changing `.1f` to `.0f` (no decimals) to demonstrate the effect. Also: `st.metric()` has an optional `delta=` parameter that shows an up/down arrow with a change value — worth mentioning as a bonus feature even if you don't implement it.
