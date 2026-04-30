# Block 8 (Optional): Theming — Applying Brand Colors

## What we are building

We are customising the dashboard's color scheme to match a company's brand guidelines — changing the primary accent color, background, and font using a simple configuration file. No code changes to `app.py` are required.

## Why this matters

This is the equivalent of changing your PowerPoint template to match the company's brand deck. The difference is that in Streamlit, you change one configuration file and the entire app updates instantly — no going slide by slide.

## What to type

You do not modify `app.py` for this block. Instead, open the file `.streamlit/config.toml` and uncomment the lines you want to activate by removing the `#` character at the start of each line.

**`.streamlit/config.toml` — current state (default neutral theme):**

```toml
[theme]
primaryColor = "#00897B"
font = "sans serif"
```

**To apply a full custom brand theme, uncomment and edit these lines:**

```toml
[theme]
# Primary accent — buttons, sliders, selected items, highlights
primaryColor = "#00897B"

# Main page background
backgroundColor = "#FFFFFF"

# Sidebar and widget background
secondaryBackgroundColor = "#F0F4F4"

# All body text color
textColor = "#1A1A2E"

# Font: "sans serif", "serif", or "monospace"
font = "sans serif"
```

**To apply a dark executive theme:**

```toml
[theme]
primaryColor    = "#00BFA5"
backgroundColor = "#1A1A2E"
secondaryBackgroundColor = "#16213E"
textColor       = "#E8F4F8"
font            = "sans serif"
```

## What each line does

- **`[theme]`** — Declares that everything below is a theme setting. This header is required.
- **`primaryColor`** — The accent colour used for interactive elements: buttons, sliders, selected multiselect chips, the spinner. Specified as a hex color code (e.g., `"#00897B"` is teal).
- **`backgroundColor`** — The color of the main page canvas. `"#FFFFFF"` is pure white; `"#F7F7F7"` is a very light warm grey.
- **`secondaryBackgroundColor`** — The color of the sidebar, text input fields, and widget backgrounds. A subtle contrast with `backgroundColor` creates visual depth.
- **`textColor`** — The color of all body text on the page. Never use pure black (`"#000000"`) — dark charcoal (`"#1A1A2E"` or `"#212121"`) is easier on the eyes.
- **`font`** — Controls the typeface used throughout the app. Options are `"sans serif"` (clean, modern), `"serif"` (traditional), or `"monospace"` (code-like). Most dashboards use sans serif.

## What you should see

After saving `config.toml` and refreshing the browser, the sidebar, buttons, and highlights will adopt the new brand color. No code in `app.py` changes at all.

## How to find your brand hex codes

1. Open your company's PowerPoint brand template.
2. Right-click any colored shape → "Format Shape" → "Fill" → "More Colors" → "Custom".
3. The hex code is shown in the box labelled `#`.

Alternatively, use an online color picker like coolors.co or simply Google "hex code picker".

## Facilitator note

This block works best as a live demo rather than a hands-on exercise, given that most participants may not know their company's exact hex codes. Open `config.toml` on the projector, change `primaryColor` from the teal to something dramatic (like `"#E53935"` for red), save the file, and let the live-refresh effect impress the room. Then switch it back. The key message: **the same dashboard works for any brand with zero code changes**. This is the moment to mention that `.streamlit/config.toml` can be committed to a company's version control system, making the brand theme automatic for every team member.
