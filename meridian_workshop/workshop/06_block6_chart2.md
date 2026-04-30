# Block 6: Chart 2 — Category Comparison (Horizontal Bar Chart)

## What we are building

We are adding a horizontal bar chart that ranks all four product categories by total revenue — and placing it side by side with the AI Insights Bot in a two-column layout. This gives managers an instant visual ranking of which categories are pulling their weight.

## Why this matters

This is the equivalent of sorting a pivot table by revenue to see your best and worst performing product lines. The horizontal layout makes it easy to read category names on the y-axis, especially in a boardroom with a projector.

## What to type

```python
# === BLOCK 6: Chart 2 — Category Comparison ===

st.subheader("Revenue & Insights by Category")

col_chart, col_bot = st.columns([0.6, 0.4])

with col_chart:
    category_df = (
        filtered_df
        .groupby("Category", as_index=False)["Revenue"]
        .sum()
        .sort_values("Revenue", ascending=True)
    )

    fig_cat = px.bar(
        category_df,
        x="Revenue",
        y="Category",
        orientation="h",
        text_auto=".0f",
        color="Revenue",
        color_continuous_scale="Teal",
        labels={"Revenue": "Revenue (INR Lakhs)", "Category": "Product Category"},
        title="Total Revenue by Category",
    )
    fig_cat.update_layout(
        plot_bgcolor="rgba(0,0,0,0)",
        xaxis=dict(gridcolor="rgba(200,200,200,0.3)"),
        coloraxis_showscale=False,
        height=380,
    )
    fig_cat.update_traces(textposition="outside")
    st.plotly_chart(fig_cat, use_container_width=True)
```

*(The AI Bot code for `col_bot` is in Block 7 — keep the `with col_chart:` block here and we will fill in `col_bot` next.)*

## What each line does

- **`col_chart, col_bot = st.columns([0.6, 0.4])`** — Splits the page into two unequal columns: the left takes 60% of the width, the right takes 40%. The numbers must add up to 1.0.
- **`with col_chart:`** — Everything indented under this block will appear in the left (60%) column. Python uses indentation to know what "belongs" inside this block.
- **`.groupby("Category", as_index=False)["Revenue"].sum()`** — Collapses all rows into one row per category, summing up the total revenue for each. This is identical to a pivot table in Excel with Category as rows and Sum of Revenue as values.
- **`.sort_values("Revenue", ascending=True)`** — Sorts categories from lowest to highest revenue. In a horizontal bar chart, ascending order means the longest (highest) bar appears at the top — which reads more naturally.
- **`px.bar(..., orientation="h")`** — `orientation="h"` flips the chart from vertical to horizontal. Now categories are on the y-axis and revenue is on the x-axis.
- **`color="Revenue"`** — Colours each bar by its revenue value — darker teal means higher revenue — giving an instant visual ranking on top of the bar length.
- **`color_continuous_scale="Teal"`** — Uses a teal colour gradient. Can be changed to "Blues", "Greens", "Reds", etc.
- **`coloraxis_showscale=False`** — Hides the colour legend bar on the right side of the chart (it's redundant since the axis already shows the values).
- **`st.plotly_chart(fig_cat, use_container_width=True)`** — Renders the chart to fill its column width (60% of the page).

## What you should see

A horizontal bar chart on the left half of the screen, with four bars — one per category — ranked from lowest to highest revenue. Beverages should be the longest bar, Ready-to-Eat the shortest. The right half of the screen will be empty until we complete Block 7. Try filtering to "2024 only" — Beverages' dominance becomes even more pronounced.

## Facilitator note

The most common question at this block is "why is the chart on the left but I coded it first?" — the answer is that `col_bot` is defined on the same line as `col_chart`; Python reserves the space for both columns at once, and we fill them one at a time. Also watch for participants forgetting the indentation under `with col_chart:` — if the `category_df` line is not indented, the code runs outside the column context and the chart appears full-width at an unexpected position on the page.
