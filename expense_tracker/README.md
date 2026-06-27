# 💰 ExpenseTrack — Flask Expense Tracker

A complete, professional Expense Tracker web application built with **Flask**, **SQLAlchemy**, and **SQLite** as the Week 4 Capstone project for my Python internship.

---

## ✨ Features

| Feature | Description |
|---|---|
| ➕ Add Expense | Record amount, category, date, and optional note |
| 📋 View All | See all expenses in a clean, sortable table |
| 🔍 Filter | Filter by category and/or date range |
| 🗑 Delete | Remove any expense entry |
| 📊 Dashboard | Visual charts — spending by category + monthly trend |
| ⬇ Export CSV | Download all expenses as a `.csv` file |
| 📱 Responsive | Works on desktop and mobile |

---

## 🛠 Tech Stack

- **Backend:** Python 3.10+, Flask 3.0
- **Database:** SQLite via Flask-SQLAlchemy ORM
- **Frontend:** Jinja2 templates, HTML5, CSS3 (custom, no Bootstrap)
- **Charts:** Chart.js (CDN)
- **Export:** Python `csv` + `io` modules (in-memory, no temp files)

---

## 📁 Project Structure

```
expense_tracker/
│
├── app.py                  # Main Flask application — all routes & models
├── requirements.txt        # Python dependencies
├── README.md               # This file
│
├── templates/
│   ├── base.html           # Navbar, flash messages, footer layout
│   ├── index.html          # All expenses list + filter form
│   ├── add_expense.html    # Add new expense form
│   └── dashboard.html      # Charts + stats overview
│
└── static/
    └── css/
        └── style.css       # Full custom stylesheet (no Bootstrap)
```

> **Note:** `expenses.db` (SQLite database) is auto-created on first run inside the project folder. You do NOT need to create it manually.

---

## ⚙️ Setup & Installation

### 1. Clone / Download the project

```bash
# If using git:
git clone <your-repo-url>
cd expense_tracker

# Or just unzip the folder and cd into it
```

### 2. Create a virtual environment

```bash
python -m venv venv

# Activate it:
# Windows:
venv\Scripts\activate

# Mac/Linux:
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the app

```bash
python app.py
```

### 5. Open in browser

```
http://127.0.0.1:5000
```

That's it! The SQLite database (`expenses.db`) is created automatically on first run.

---

## 🗄️ Database Schema

**Table: `expense`**

| Column | Type | Description |
|---|---|---|
| `id` | Integer (PK) | Auto-increment primary key |
| `amount` | Float | Expense amount in PKR |
| `category` | String(50) | E.g. Food, Transport, Shopping |
| `date` | Date | Date of the expense |
| `note` | String(200) | Optional description |

---

## 📊 Dashboard Calculations

The dashboard (`/dashboard` route in `app.py`) computes:

- **This Month Total** — filters expenses where month + year match today using `db.extract()`
- **Category Breakdown** — `GROUP BY category` with `SUM(amount)` — fed into Chart.js doughnut
- **Monthly Trend** — `GROUP BY strftime('%Y-%m', date)` — fed into Chart.js bar chart

---

## 📤 CSV Export

Hitting `/export` triggers an in-memory CSV build using Python's `io.StringIO` + `csv.writer`. No temporary files are written to disk. The browser receives it as a file download with `Content-Disposition: attachment`.

---

## 📸 Screenshots

_(Add screenshots of your running app here)_

- Dashboard view
- Expenses list with filters
- Add expense form
- CSV export

---

## ✍️ Reflection — My Python Journey

Starting this internship, I could barely write a function. Week 1 was pure Python basics — variables, loops, functions. Week 2 introduced file handling and automation with scripts that actually did things. Week 3 brought APIs and how the web works under the hood with Flask routes and JSON.

But Week 4 was different. Building this Expense Tracker made everything click together. I now understand why SQLAlchemy exists — writing raw SQL for every query would be chaos. I understand why templates like Jinja2 are powerful — the same HTML file renders 200 different expense lists. I understand why Flask's routing is elegant — a URL is just a Python function.

The hardest part was the dashboard: calculating monthly totals with `db.extract()` and formatting data for Chart.js took real debugging. But seeing the chart appear with my actual data was the most satisfying moment of the internship.

I went from "what is a variable" to "I built a full web app with a database, charts, and CSV export." That's a real transformation in 4 weeks.

---

## 🔭 Next Areas to Explore

1. **Django** — I want to see how a batteries-included framework compares to Flask, especially Django's built-in admin panel and ORM migrations.
2. **Data Engineering** — pandas, data pipelines, and working with large datasets. The CSV export in this project made me curious about doing more serious data processing with Python.

---

## 👤 Author

Faraz Ul Zaman
