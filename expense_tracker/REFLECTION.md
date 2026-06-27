# ✍️ TASK 02 — Reflection & Next Steps

## 200-Word Reflection — My Python Journey

Starting this internship, I could barely write a function. Week 1 was pure Python basics — variables, loops, and functions that ran line by line. Week 2 introduced file handling and automation: writing scripts that actually did real things automatically without me clicking buttons. Week 3 brought Flask APIs and how the web works under the hood — routes, JSON responses, and HTTP methods started making sense.

But Week 4 was where everything came together. Building this Expense Tracker made me realize why each piece existed. SQLAlchemy showed me why raw SQL for every query would be messy — the ORM makes the database feel like Python objects. Jinja2 templates showed me how one HTML file can render hundreds of different pages. Flask routing showed me how elegant a URL can be — just a Python function.

The hardest part was the dashboard: calculating monthly totals with `db.extract()` and formatting the data correctly for Chart.js required real debugging patience. But when the chart finally appeared with real data, it was the most satisfying moment of the internship.

I went from "what is a variable" to building a full web app with a database, charts, filters, and CSV export. That is a real transformation in 4 weeks.

---

## 🔭 2 Python Areas to Explore Next

1. **Django** — I want to see how a batteries-included framework compares to Flask. Django's built-in admin panel, migrations, and authentication system are things I had to build manually here.

2. **Data Engineering** — pandas, data pipelines, and large dataset processing. The CSV export in this project made me curious about doing serious data analysis with Python using tools like pandas and NumPy.
