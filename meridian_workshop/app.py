# =============================================================================
# Meridian Consumer Goods Ltd. — Performance Dashboard
# app.py  |  STARTER FILE — participants fill in the TODO sections
# =============================================================================

# === BLOCK 1: Imports and Page Config ===
# (Pre-filled — you do not need to type this block)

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


# === BLOCK 2: Load Data ===
# (Pre-filled — you do not need to type this block)

@st.cache_data  # This decorator means the file is only read once — not on every click.
def load_data():
    df = pd.read_csv("data/meridian_data.csv")
    return df

df = load_data()


# === BLOCK 3: Sidebar Filters ===

# This line adds a title to the left-hand filter panel.
st.sidebar.header("Filters")
st.sidebar.markdown("Use these filters to slice the data by year, region, or product category.")

# TODO: Create a multiselect filter for Year.
# Hint: first get the unique years from df["Year"], sort them, then pass to st.sidebar.multiselect()
all_years = sorted(df["Year"].unique().tolist())
selected_years = st.sidebar.multiselect(
    "Select Year(s)",
    options=all_years,
    default=all_years,  # By default, all years are selected.
)

# TODO: Create a multiselect filter for Region.
# Same pattern as the year filter above — use df["Region"] to get the options.
all_regions = sorted(df["Region"].unique().tolist())
selected_regions = st.sidebar.multiselect(
    "Select Region(s)",
    options=all_regions,
    default=all_regions,
)

# TODO: Create a multiselect filter for Category.
all_categories = sorted(df["Category"].unique().tolist())
selected_categories = st.sidebar.multiselect(
    "Select Category(s)",
    options=all_categories,
    default=all_categories,
)

# TODO: Apply all three filters to the dataframe.
# This creates a new dataframe that only contains rows matching what the manager selected.
# Think of this like applying three simultaneous filters in Excel.
filtered_df = df[
    df["Year"].isin(selected_years) &
    df["Region"].isin(selected_regions) &
    df["Category"].isin(selected_categories)
]

# Safety check — shows a warning if the filter combination returns no rows.
if filtered_df.empty:
    st.warning("No data matches your current filter selection. Please adjust the sidebar filters.")
    st.stop()


# === BLOCK 4: KPI Row ===

st.subheader("Headline Numbers")

# TODO: Create three columns side by side for the three KPI cards.
# st.columns(3) splits the page into 3 equal sections.
kpi1, kpi2, kpi3 = st.columns(3)

# TODO: Fill in KPI 1 — Total Revenue.
# .sum() adds up all the revenue values in the filtered data.
total_revenue = filtered_df["Revenue"].sum()
kpi1.metric(
    label="Total Revenue (INR Lakhs)",
    value=f"₹ {total_revenue:,.1f}",  # f-string formats the number with commas and 1 decimal.
)

# TODO: Fill in KPI 2 — Average Gross Margin %.
# .mean() calculates the average of all gross margin values.
avg_margin = filtered_df["Gross_Margin_Pct"].mean()
kpi2.metric(
    label="Avg Gross Margin %",
    value=f"{avg_margin:.1f}%",
)

# TODO: Fill in KPI 3 — Total Units Sold.
total_units = filtered_df["Units_Sold"].sum()
kpi3.metric(
    label="Total Units Sold",
    value=f"{total_units:,.0f}",
)

st.divider()  # Draws a horizontal line to separate sections.


# === BLOCK 5: Chart 1 — Revenue Trend (Grouped Bar by Quarter) ===

st.subheader("Revenue by Quarter — Year-on-Year Comparison")

# TODO: Group the filtered data by Year and Quarter, summing up Revenue for each combination.
# This is equivalent to a pivot table in Excel grouped by Year and Quarter.
quarterly_df = (
    filtered_df
    .groupby(["Year", "Quarter"], as_index=False)["Revenue"]
    .sum()
)

# This ensures Q1, Q2, Q3, Q4 appear in the correct left-to-right order on the chart.
quarter_order = ["Q1", "Q2", "Q3", "Q4"]
quarterly_df["Quarter"] = pd.Categorical(
    quarterly_df["Quarter"], categories=quarter_order, ordered=True
)
quarterly_df = quarterly_df.sort_values(["Quarter", "Year"])

# TODO: Build the grouped bar chart using Plotly Express.
# barmode="group" puts bars for different years side-by-side (not stacked).
fig_trend = px.bar(
    quarterly_df,
    x="Quarter",           # Quarters go along the bottom axis.
    y="Revenue",           # Revenue is the height of each bar.
    color="Year",          # Each year gets a different colour.
    barmode="group",       # Side-by-side bars, not stacked.
    text_auto=".0f",       # Show the revenue number on top of each bar.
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

# TODO: Render the chart on the page at full width.
st.plotly_chart(fig_trend, use_container_width=True)

st.divider()


# === BLOCK 6: Chart 2 — Category Comparison (Horizontal Bar) ===

st.subheader("Revenue & Insights by Category")

# TODO: Split this row into two columns — 60% for the chart, 40% for the bot.
col_chart, col_bot = st.columns([0.6, 0.4])

with col_chart:
    # TODO: Group by Category and sum Revenue. Sort so the longest bar appears at the top.
    category_df = (
        filtered_df
        .groupby("Category", as_index=False)["Revenue"]
        .sum()
        .sort_values("Revenue", ascending=True)
    )

    # TODO: Build a horizontal bar chart (orientation="h" makes bars go left-to-right).
    fig_cat = px.bar(
        category_df,
        x="Revenue",
        y="Category",
        orientation="h",       # Horizontal bars — category names are easier to read.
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


# === BLOCK 7: AI Insights Bot ===

with col_bot:
    st.markdown("### 💬 AI Insights Bot")
    st.caption("Select a business question to get a data-backed insight.")

    # TODO: Define a dictionary of questions and their pre-written answers.
    # A dictionary in Python is like a lookup table — question on the left, answer on the right.
    questions = {
        "— Select a question —": "",
        "Why did revenue dip in 2023?": (
            "Meridian experienced broad-based headwinds in 2023, with total revenue declining "
            "roughly 9% versus the 2022 baseline. Beverages were hit hardest (–12% YoY), while "
            "Ready-to-Eat saw the sharpest margin erosion — falling below 21% gross margin. "
            "The pattern points to a combination of raw-material inflation squeezing margins "
            "and cautious consumer spending suppressing volumes. The strong 2024 recovery "
            "confirms these were largely cyclical pressures, not structural ones."
        ),
        "What is driving Beverages' strong growth in 2024?": (
            "Beverages is the standout story of the three-year period. Revenue grew ~38% "
            "versus the 2022 baseline, but the more telling signal is margin expansion — "
            "from ~47–48% gross margin in 2022 to over 53% in 2024. This combination of "
            "volume and margin growth suggests premiumisation is working: consumers are "
            "trading up to higher-value SKUs, and the brand no longer needs heavy promotional "
            "support to drive volumes. Marketing spend as a % of revenue dropped from 11% "
            "in 2022 to ~9% in 2024, even as absolute sales surged."
        ),
        "Why is East the weakest region consistently?": (
            "The East region generates roughly 40–45% of North's revenue across all "
            "categories, despite comparable addressable markets. More concerning, its "
            "2023 decline was disproportionately severe (–18% vs the company average of –9%), "
            "and the 2024 recovery has been slower and shallower. This asymmetry points to "
            "distribution gaps and lower brand penetration rather than weak consumer demand. "
            "A targeted distribution expansion or a regional go-to-market rethink in East "
            "could add meaningful incremental revenue without requiring new product investment."
        ),
        "Is Ready-to-Eat worth continuing to invest in?": (
            "Ready-to-Eat is the most concerning segment in the portfolio. Gross margins have "
            "compressed from ~23% in 2022 to below 20% in 2024, while marketing spend as a "
            "percentage of revenue has increased — a classic sign of a category fighting "
            "for relevance with declining returns. Without a product repositioning, a pricing "
            "reset, or aggressive SKU rationalisation, continued investment here dilutes "
            "overall portfolio profitability. A strategic review is warranted."
        ),
        "Which quarter is consistently the strongest?": (
            "Q4 is consistently the highest-revenue quarter across all three years, categories, "
            "and regions — driven by festive season demand, particularly for Snacks and "
            "Beverages. Q4 2024 set a new company record, with total revenue exceeding all "
            "prior Q4 benchmarks. This seasonal pattern has important supply-chain implications: "
            "capacity planning, trade promotions, and inventory build-up should all be sequenced "
            "backward from an October demand peak."
        ),
        "How has gross margin trended across the portfolio?": (
            "The portfolio tells a bifurcated margin story. Beverages gross margins have expanded "
            "by 6–7 percentage points since 2022, and Snacks have improved modestly. Dairy has "
            "remained broadly stable. Ready-to-Eat has seen consistent compression every year, "
            "dragging the overall portfolio average down. Stripping out Ready-to-Eat, the "
            "remaining three categories show a healthy, improving margin profile that reflects "
            "growing pricing power and operational efficiency across the core business."
        ),
        "Which region-category is the single biggest revenue driver?": (
            "North Beverages is Meridian's single largest revenue contributor, surpassing "
            "₹800 Lakhs for the full year in 2024. This concentration is a double-edged sword: "
            "it reflects genuine brand strength but also means the company's top line is "
            "sensitive to competitive disruption in that one segment. Diversifying the revenue "
            "base — particularly by accelerating South Beverages and West Snacks — would reduce "
            "this concentration risk."
        ),
        "What does the 2024 recovery tell us about the business model?": (
            "The 2024 recovery is not just a revenue bounce — it reveals the resilience of "
            "Meridian's core business model. Beverages and Snacks recovered to above 2022 "
            "levels on both revenue and margin, suggesting the 2023 dip was demand-led rather "
            "than caused by permanent competitive damage. The company's ability to expand "
            "margins while growing volumes indicates growing pricing power. The key risk is "
            "that Ready-to-Eat and the East region have not participated in this recovery — "
            "those two gaps deserve dedicated management attention."
        ),
    }

    # TODO: Add a dropdown (selectbox) so the manager can pick a question.
    selected_question = st.selectbox(
        "Choose a question:",
        options=list(questions.keys()),
    )

    # TODO: Show the matching insight when a real question is selected.
    # This is an "if" statement — it only runs when the manager has chosen something.
    if selected_question and selected_question != "— Select a question —":
        st.markdown("---")
        st.markdown(f"**{selected_question}**")
        st.info(questions[selected_question])  # st.info() shows text in a blue info box.
