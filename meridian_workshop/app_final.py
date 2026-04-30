# =============================================================================
# Meridian Consumer Goods Ltd. — Performance Dashboard
# app_final.py  |  Fully working reference version (no TODOs)
# =============================================================================

# === BLOCK 1: Imports and Page Config ===

import streamlit as st
import pandas as pd
import plotly.express as px

# Tell Streamlit to use the full browser width and set the tab title.
st.set_page_config(
    page_title="Meridian Performance Dashboard",
    layout="wide",
    page_icon="📊",
)

# Main title shown at the top of every page.
st.title("📊 Meridian Consumer Goods — Performance Dashboard")
st.caption("3-Year Financial Review · 2022 – 2024 · All figures in INR Lakhs")


# === BLOCK 2: Load Data ===

@st.cache_data  # Cache the data so the file is only read once per session.
def load_data():
    df = pd.read_csv("data/meridian_data.csv")
    return df

df = load_data()


# === BLOCK 3: Sidebar Filters ===

st.sidebar.header("Filters")
st.sidebar.markdown("Use these filters to slice the data by year, region, or product category.")

# Year filter — managers can focus on a single year or compare across years.
all_years = sorted(df["Year"].unique().tolist())
selected_years = st.sidebar.multiselect(
    "Select Year(s)",
    options=all_years,
    default=all_years,
)

# Region filter — shows only the geographies the manager cares about.
all_regions = sorted(df["Region"].unique().tolist())
selected_regions = st.sidebar.multiselect(
    "Select Region(s)",
    options=all_regions,
    default=all_regions,
)

# Category filter — narrows the view to specific product lines.
all_categories = sorted(df["Category"].unique().tolist())
selected_categories = st.sidebar.multiselect(
    "Select Category(s)",
    options=all_categories,
    default=all_categories,
)

# Apply all three filters at once to produce one clean filtered dataframe.
# This single filtered dataframe powers every chart and KPI on the page.
filtered_df = df[
    df["Year"].isin(selected_years) &
    df["Region"].isin(selected_regions) &
    df["Category"].isin(selected_categories)
]

# Safety check: if the user deselects everything, show a friendly warning.
if filtered_df.empty:
    st.warning("No data matches your current filter selection. Please adjust the sidebar filters.")
    st.stop()


# === BLOCK 4: KPI Row ===

st.subheader("Headline Numbers")

# Split the top section into three equal columns — one KPI card per column.
kpi1, kpi2, kpi3 = st.columns(3)

# KPI 1: Total Revenue — sum of all revenue in the filtered selection.
total_revenue = filtered_df["Revenue"].sum()
kpi1.metric(
    label="Total Revenue (INR Lakhs)",
    value=f"₹ {total_revenue:,.1f}",
)

# KPI 2: Average Gross Margin % — a simple average across filtered rows.
avg_margin = filtered_df["Gross_Margin_Pct"].mean()
kpi2.metric(
    label="Avg Gross Margin %",
    value=f"{avg_margin:.1f}%",
)

# KPI 3: Total Units Sold — how many individual products left the shelf.
total_units = filtered_df["Units_Sold"].sum()
kpi3.metric(
    label="Total Units Sold",
    value=f"{total_units:,.0f}",
)

st.divider()


# === BLOCK 5: Chart 1 — Revenue Trend (Grouped Bar by Quarter) ===

st.subheader("Revenue by Quarter — Year-on-Year Comparison")

# Group the filtered data: add up revenue for each Year + Quarter combination.
quarterly_df = (
    filtered_df
    .groupby(["Year", "Quarter"], as_index=False)["Revenue"]
    .sum()
)

# Sort quarters in natural order so Q1 → Q4 reads left to right on the chart.
quarter_order = ["Q1", "Q2", "Q3", "Q4"]
quarterly_df["Quarter"] = pd.Categorical(
    quarterly_df["Quarter"], categories=quarter_order, ordered=True
)
quarterly_df = quarterly_df.sort_values(["Quarter", "Year"])

# Build a grouped bar chart — each cluster of bars is one quarter,
# each bar within the cluster is a different year.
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

# Use the full page width for this chart — it is the primary view.
st.plotly_chart(fig_trend, use_container_width=True)

st.divider()


# === BLOCK 6: Chart 2 — Category Comparison (Horizontal Bar) ===

st.subheader("Revenue & Insights by Category")

# Split this section into two columns: chart on the left, bot on the right.
col_chart, col_bot = st.columns([0.6, 0.4])

with col_chart:
    # Add up revenue for each product category across all filtered rows.
    category_df = (
        filtered_df
        .groupby("Category", as_index=False)["Revenue"]
        .sum()
        .sort_values("Revenue", ascending=True)  # Longest bar at top when horizontal.
    )

    # Build a horizontal bar chart — easy to read category names on the y-axis.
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


# === BLOCK 7: AI Insights Bot ===

with col_bot:
    st.markdown("### 💬 AI Insights Bot")
    st.caption("Select a business question to get a data-backed insight.")

    # Pre-written questions the manager picks from a dropdown.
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
            "for relevance with declining returns. Revenue has barely recovered to 2022 levels "
            "even in the best regions. Without a product repositioning, a pricing reset, or "
            "aggressive SKU rationalisation, continued investment here dilutes overall "
            "portfolio profitability. A strategic review is warranted."
        ),
        "Which quarter is consistently the strongest?": (
            "Q4 is consistently the highest-revenue quarter across all three years, categories, "
            "and regions — driven by festive season demand, particularly for Snacks and "
            "Beverages. Q4 2024 set a new company record, with total revenue exceeding all "
            "prior Q4 benchmarks. Q3 is the second-strongest quarter, benefiting from "
            "summer-driven Beverages demand. This seasonal pattern has important supply-chain "
            "implications: capacity planning, trade promotions, and inventory build-up should "
            "all be sequenced backward from an October demand peak."
        ),
        "How has gross margin trended across the portfolio?": (
            "The portfolio tells a bifurcated margin story. Beverages gross margins have expanded "
            "by 6–7 percentage points since 2022, and Snacks have improved modestly (~1–2 points). "
            "Dairy has remained broadly stable. Ready-to-Eat, however, has seen consistent "
            "compression every year, dragging the overall portfolio average down. Stripping out "
            "Ready-to-Eat, the remaining three categories show a healthy, improving margin profile "
            "that reflects improving pricing power and operational efficiency across the core "
            "business."
        ),
        "Which region-category is the single biggest revenue driver?": (
            "North Beverages is Meridian's single largest revenue contributor, accounting for "
            "a disproportionate share of total company revenue — particularly in 2024, where "
            "it surpassed ₹800 Lakhs for the full year. This concentration is a double-edged "
            "sword: while it reflects genuine brand strength, it also means the company's "
            "top line is sensitive to competitive disruption or distribution issues in that "
            "one segment. Diversifying the revenue base — particularly by accelerating "
            "South Beverages and West Snacks — would reduce this concentration risk."
        ),
        "What does the 2024 recovery tell us about the business model?": (
            "The 2024 recovery is not just a revenue bounce — it reveals the resilience of "
            "Meridian's core business model. Beverages and Snacks recovered to above 2022 "
            "levels on both revenue and margin, suggesting that the 2023 dip was demand-led "
            "rather than caused by permanent competitive or structural damage. The company's "
            "ability to expand margins while growing volumes in its top two categories indicates "
            "growing pricing power. The key strategic risk is that Ready-to-Eat and the East "
            "region have not participated in this recovery — and those two gaps deserve "
            "dedicated management attention."
        ),
    }

    selected_question = st.selectbox(
        "Choose a question:",
        options=list(questions.keys()),
    )

    # Show the pre-written insight when the manager picks a real question.
    if selected_question and selected_question != "— Select a question —":
        st.markdown("---")
        st.markdown(f"**{selected_question}**")
        st.info(questions[selected_question])


# =============================================================================
# OPTIONAL THEMING — HOW TO CUSTOMISE BRAND COLORS
# =============================================================================
# To apply Meridian brand colors, edit the file:
#   .streamlit/config.toml
#
# Example config.toml entries:
#
# [theme]
# primaryColor    = "#00897B"   # Teal — used for buttons and highlights
# backgroundColor = "#FFFFFF"   # White — main page background
# secondaryBackgroundColor = "#F5F5F5"  # Light grey — sidebar background
# textColor       = "#212121"   # Charcoal — all body text
# font            = "sans serif"
#
# You can also apply a dark theme:
# backgroundColor = "#1E1E1E"
# secondaryBackgroundColor = "#2D2D2D"
# textColor = "#FAFAFA"
# =============================================================================
