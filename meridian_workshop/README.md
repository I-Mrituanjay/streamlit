# Meridian Performance Dashboard — Setup Guide

Welcome to the workshop. Follow these steps exactly and your dashboard will be running in under 5 minutes.

---

## What you need before you start

- Windows 10 or Windows 11
- Python 3.10, 3.11, or 3.12 installed
  - To check: open Command Prompt and type `python --version` then press Enter
  - You should see something like `Python 3.11.5`
  - If you see an error, ask your facilitator before continuing

---

## Step 1 — Open the Command Prompt

Press the **Windows key**, type **cmd**, and press **Enter**.

A black window will open. This is where you will type all the commands below.

---

## Step 2 — Navigate to the workshop folder

Type the following command and press **Enter**:

```
cd Desktop\meridian_workshop
```

You should see the prompt change to show `meridian_workshop` at the end. That tells you you're in the right place.

> If the folder is somewhere other than your Desktop, replace `Desktop\meridian_workshop` with the correct path.

---

## Step 3 — Create a virtual environment

A virtual environment is an isolated Python workspace. It keeps the packages for this workshop separate from everything else on your computer.

Type this and press **Enter**:

```
python -m venv venv
```

Wait a few seconds. You will not see much output — that is normal.

---

## Step 4 — Activate the virtual environment

Type this exactly and press **Enter**:

```
venv\Scripts\activate
```

You should see `(venv)` appear at the very beginning of the prompt line, like this:

```
(venv) C:\Users\YourName\Desktop\meridian_workshop>
```

> **Important:** You must do this step every time you open a new Command Prompt window. If you close and reopen the terminal, run this command again before anything else.

---

## Step 5 — Install the required packages

Type this and press **Enter**:

```
pip install -r requirements.txt
```

This will download and install Streamlit, Pandas, and Plotly. It may take 1–3 minutes depending on your internet speed. You will see a lot of text scrolling — that is normal. Wait until the prompt comes back.

---

## Step 6 — Run the dashboard

Type this and press **Enter**:

```
streamlit run app.py
```

Your browser should automatically open to `http://localhost:8501` and show the Meridian Dashboard.

If the browser does not open automatically, open Chrome or Edge and go to:

```
http://localhost:8501
```

---

## Step 7 — Keep the terminal open

The terminal window must stay open while you are using the dashboard. If you close it, the dashboard will stop working.

To stop the dashboard, click inside the terminal and press **Ctrl + C**.

---

## How to edit the code

Open `app.py` in any text editor. The workshop uses **Visual Studio Code** (VS Code).

To open the file in VS Code from the terminal, type:

```
code app.py
```

After making any change, press **Ctrl + S** to save. The browser will automatically refresh to show the updated dashboard.

---

## Files in this folder

| File | What it is |
|---|---|
| `app.py` | The starter file — this is what you build during the workshop |
| `app_final.py` | The completed reference version — use this if you fall behind |
| `data/meridian_data.csv` | The Meridian dataset (192 rows) |
| `.streamlit/config.toml` | Theme and color settings |
| `requirements.txt` | List of packages to install |
| `workshop/` | Folder with one guide per code block + facilitator notes |

---

## Something went wrong?

**"No module named streamlit"**
→ Your virtual environment is not activated. Run `venv\Scripts\activate` and try again.

**"No such file or directory: data/meridian_data.csv"**
→ You are running from the wrong folder. Make sure your terminal prompt shows `meridian_workshop` and run `streamlit run app.py` again.

**The browser opened but shows an error**
→ Read the error message — it will name the exact line in `app.py` that failed. Fix that line, save, and the browser will auto-refresh.

**Still stuck?**
→ Open `app_final.py` instead: `streamlit run app_final.py` — this is the fully working version.
