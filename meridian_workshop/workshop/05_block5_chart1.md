# Block 5: Chart 1 — Revenue Trend (Grouped Bar Chart)

## What we are building

We are adding the primary chart of the dashboard: a grouped bar chart showing quarterly revenue for each year, side by side, so managers can instantly see whether the business grew or shrank quarter by quarter across 2022, 2023, and 2024.

## Why this matters

This is the visual equivalent of a YoY comparison table in a board presentation — except the chart is interactive, filters respond to the sidebar in real time, and the audience can hover over any bar to see the exact number. No slide editing, no copy-pasting.

## What to type

```python
# === BLOCK 5: Chart 1 — Revenue Trend ===

st.subheader("Revenue by Quarter — Year-on-Year Comparison")

quarterly_df = (
    filtered_df
    .groupby(["Year", "Quarter"], as_index=False)["Revenue"]
    .sum()
)

quarter_order = ["Q1", "Q2", "Q3", "Q4"]
quarterly_df["Quarter"] = pd.Categorical(
    quarterly_df["Quarter"], categories=quarter_order, ordered=True
)
quarterly_df = quarterly_df.sort_values(["Quarter", "Year"])

fig_trend = px.bar(
    quarterly_df,
    x="Quarter",
    y="Revenue",
    color="Year",
    barmode="group",
    text_auto=".0f",
    color_discrete_sequence=px.colors.qualitative.Set2,
    labels={"Revenue": "Revenue (INR Lakhs)", "Quarter": "Quarter"},
    title="Quarterly Revenue — All Selected Filters",
)
fig_trend.update_layout(
    legend_title_text="Year",
    plot_bgcolor="rgba(0,0,0,0)",
    yaxis=dict(gridcolor="rgba(200,200,200,0.3)"),
    height=420,
)
fig_trend.update_traces(textposition="outside")

st.plotly_chart(fig_trend, use_container_width=True)

st.divider()
```

## What each line does

- **`.groupby(["Year", "Quarter"], as_index=False)["Revenue"].sum()`** — Groups all filtered rows by Year and Quarter combination, then adds up the Revenue for each group. Think of it as a pivot table with Year and Quarter as row headers and Revenue as the value field.
- **`pd.Categorical(..., ordered=True)`** — Tells Python that Q1, Q2, Q3, Q4 are in a specific order — without this, the chart might sort quarters alphabetically (Q1, Q2, Q3, Q4 would still be correct, but Q4 could sort before Q1 in some edge cases). This line guarantees correct ordering.
- **`.sort_values(["Quarter", "Year"])`** — Sorts the grouped data so Q1 always appears before Q2 on the chart, and within each quarter, years appear in order.
- **`px.bar(...)`** — Creates a bar chart. We pass the grouped data table and tell Plotly which column goes on which axis.
- **`x="Quarter"`** — Quarters go along the bottom (horizontal) axis.
- **`y="Revenue"`** — Revenue determines the height of each bar.
- **`color="Year"`** — Each year (2022, 2023, 2024) gets a different colour, automatically.
- **`barmode="group"`** — Places bars for different years side by side within each quarter cluster, rather than stacking them.
- **`text_auto=".0f"`** — Automatically writes the revenue number on top of each bar, rounded to zero decimal places.
- **`color_discrete_sequence=px.colors.qualitative.Set2`** — Uses a professional colour palette. Set2 is colourblind-friendly.
- **`fig_trend.update_layout(...)`** — Fine-tunes the chart appearance: removes the chart background (`plot_bgcolor`), adds faint gridlines, and sets the chart height in pixels.
- **`fig_trend.update_traces(textposition="outside")`** — Moves the revenue labels to sit above each bar rather than inside it, so they are always readable.
- **`st.plotly_chart(fig_trend, use_container_width=True)`** — Renders the chart on the page. `use_container_width=True` stretches it to fill the full page width.

## What you should see

A grouped bar chart with four clusters (Q1–Q4) and three bars per cluster (2022, 2023, 2024) in different colours. The 2023 bars should visibly shorter than 2022 (the dip), and 2024 bars should be the tallest (the recovery). Hover over any bar to see the exact revenue value in a tooltip. Change the Category filter to "Beverages only" — the chart should update and the 2024 bars should dramatically tower over 2022.

## Facilitator note

This chart generates the most "wow" moment in the session. Once the chart appears, ask participants to try filtering to "Beverages only" vs "Ready_to_Eat only" and compare what they see — the contrast between the breakout performer and the struggling category tells the whole business story visually. Common mistake: forgetting the closing parenthesis on the `px.bar()` call — Python will show `SyntaxError: unexpected EOF`. Also, `groupby()` requires `as_index=False` — without it, the grouped result has a different structure that Plotly cannot read directly.
