# Block 7: AI Insights Bot

## What we are building

We are adding an "AI Insights Bot" panel to the right side of the screen — a dropdown with 8 pre-written business questions, each linked to a well-researched analytical insight about the Meridian dataset. When a manager selects a question, the answer appears instantly below.

## Why this matters

This is the equivalent of having a management consultant on standby who has read all the data and can answer questions in plain English — without live API calls, internet access, or any AI subscription. It works entirely offline using a simple lookup table.

## What to type

This code goes inside `with col_bot:` — it is part of the same two-column layout as Block 6. Make sure it is at the same indentation level as the `with col_chart:` block above.

```python
# === BLOCK 7: AI Insights Bot ===

with col_bot:
    st.markdown("### 💬 AI Insights Bot")
    st.caption("Select a business question to get a data-backed insight.")

    questions = {
        "— Select a question —": "",
        "Why did revenue dip in 2023?": (
            "Meridian experienced broad-based headwinds in 2023, with total revenue declining "
            "roughly 9% versus the 2022 baseline. Beverages were hit hardest (–12% YoY), while "
            "Ready-to-Eat saw the sharpest margin erosion — falling below 21% gross margin. "
            "The pattern points to raw-material inflation and cautious consumer spending. "
            "The strong 2024 recovery confirms these were cyclical pressures, not structural ones."
        ),
        "What is driving Beverages' strong growth in 2024?": (
            "Beverages grew ~38% versus the 2022 baseline. The more telling signal is margin "
            "expansion — from ~47% gross margin in 2022 to over 53% in 2024. This volume + "
            "margin combination suggests premiumisation is working: consumers are trading up "
            "to higher-value SKUs, and marketing spend as a % of revenue dropped from 11% "
            "in 2022 to ~9% in 2024, even as absolute sales surged."
        ),
        "Why is East the weakest region consistently?": (
            "East generates roughly 40–45% of North's revenue despite comparable markets. "
            "Its 2023 decline was disproportionately severe (–18% vs the company's –9% average), "
            "and the 2024 recovery has been slower. This asymmetry points to distribution gaps "
            "and lower brand penetration rather than weak consumer demand — a distribution "
            "expansion could unlock meaningful incremental revenue without new product investment."
        ),
        "Is Ready-to-Eat worth continuing to invest in?": (
            "Ready-to-Eat is the most concerning segment. Gross margins have compressed from "
            "~23% in 2022 to below 20% in 2024, while marketing spend as a percentage of "
            "revenue has increased — a classic sign of a category fighting for relevance with "
            "declining returns. Without product repositioning or SKU rationalisation, continued "
            "investment here dilutes overall portfolio profitability. A strategic review is warranted."
        ),
        "Which quarter is consistently the strongest?": (
            "Q4 is the highest-revenue quarter across all three years, categories, and regions — "
            "driven by festive season demand for Snacks and Beverages. Q4 2024 set a new company "
            "record. This seasonal pattern has supply-chain implications: capacity planning, trade "
            "promotions, and inventory build-up should all be sequenced backward from an October "
            "demand peak."
        ),
        "How has gross margin trended across the portfolio?": (
            "Beverages gross margins expanded 6–7 percentage points since 2022; Snacks improved "
            "modestly; Dairy held steady. Ready-to-Eat has compressed every year, dragging the "
            "overall portfolio average down. Stripping out Ready-to-Eat, the remaining three "
            "categories show a healthy, improving margin profile reflecting growing pricing power "
            "and operational efficiency."
        ),
        "Which region-category is the biggest revenue driver?": (
            "North Beverages is Meridian's single largest revenue contributor, surpassing "
            "₹800 Lakhs for the full year in 2024. This concentration is a double-edged sword: "
            "brand strength on one side, top-line sensitivity to disruption on the other. "
            "Accelerating South Beverages and West Snacks would reduce this concentration risk "
            "without requiring new category investment."
        ),
        "What does the 2024 recovery tell us about the business model?": (
            "The 2024 recovery reveals resilience in the core business. Beverages and Snacks "
            "recovered above 2022 levels on both revenue and margin, confirming the 2023 dip "
            "was demand-led rather than competitively structural. Expanding margins alongside "
            "volume growth signals growing pricing power. The key risk: Ready-to-Eat and East "
            "have not participated in this recovery — those two gaps deserve dedicated attention."
        ),
    }

    selected_question = st.selectbox(
        "Choose a question:",
        options=list(questions.keys()),
    )

    if selected_question and selected_question != "— Select a question —":
        st.markdown("---")
        st.markdown(f"**{selected_question}**")
        st.info(questions[selected_question])
```

## What each line does

- **`with col_bot:`** — Everything indented under this block appears in the right (40%) column alongside the chart.
- **`st.markdown("### 💬 AI Insights Bot")`** — Adds a heading with an emoji. `###` in Markdown means a medium-sized heading.
- **`questions = { ... }`** — A Python dictionary — think of it as a lookup table where each question (the "key") is linked to its pre-written answer (the "value"). The colon `:` separates each key from its value.
- **`"— Select a question —": ""`** — The first option in the dropdown is a placeholder with an empty answer, so nothing appears until the manager makes a real selection.
- **`st.selectbox("Choose a question:", options=list(questions.keys()))`** — Creates a single-choice dropdown. `list(questions.keys())` extracts all the question strings from the dictionary to use as the dropdown options.
- **`selected_question = st.selectbox(...)`** — Stores whatever the manager selected. This variable updates every time they pick a different question.
- **`if selected_question and selected_question != "— Select a question —":`** — Only shows an answer if the manager has picked a real question (not the placeholder).
- **`st.markdown(f"**{selected_question}**")`** — Repeats the question in bold text above the answer, so the page is self-explanatory.
- **`st.info(questions[selected_question])`** — Looks up the answer in the dictionary using the selected question as the key, then displays it in a blue information box.

## What you should see

The right column now has a "💬 AI Insights Bot" heading, a dropdown, and — when a question is selected — a bold question and a blue text box with the insight. Try selecting "Why is East the weakest region consistently?" and then filter the sidebar to "East only" to see the data and the insight side by side.

## Facilitator note

This block generates the most excitement in the room. Managers immediately start asking "can we connect this to real ChatGPT?" — which is a great signal. The honest answer is yes, with a few more lines of code using the OpenAI or Anthropic API. Suggest it as a natural next step without going into implementation details. Also watch out for dictionary syntax errors — every question string must end with a `":"` before the opening parenthesis of the answer, and every answer must close its parenthesis before the next comma. A single misplaced comma or missing bracket will cause a `SyntaxError`.
