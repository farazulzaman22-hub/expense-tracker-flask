"""
Expense Tracker Web Application
Flask + SQLAlchemy + SQLite
Capstone Project
Author: Faraz Ul Zaman
"""

from flask import Flask, render_template, request, redirect, url_for, flash, make_response
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime, date
import csv
import io

# ─── App Setup ────────────────────────────────────────────────────────────────
app = Flask(__name__)
app.config['SECRET_KEY'] = 'expense-tracker-secret-2026'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///expenses.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# ─── Database Model ────────────────────────────────────────────────────────────
class Expense(db.Model):
    """Single expense entry stored in SQLite via SQLAlchemy ORM."""
    id       = db.Column(db.Integer, primary_key=True)
    amount   = db.Column(db.Float,   nullable=False)
    category = db.Column(db.String(50), nullable=False)
    date     = db.Column(db.Date,    nullable=False, default=date.today)
    note     = db.Column(db.String(200), nullable=True)

    def __repr__(self):
        return f'<Expense {self.id}: {self.category} {self.amount}>'


# ─── Routes ───────────────────────────────────────────────────────────────────

@app.route('/')
def index():
    """Home page — show all expenses with optional filters."""
    category_filter = request.args.get('category', '')
    date_from       = request.args.get('date_from', '')
    date_to         = request.args.get('date_to', '')

    query = Expense.query

    # Apply category filter if provided
    if category_filter:
        query = query.filter(Expense.category == category_filter)

    # Apply date range filters if provided
    if date_from:
        query = query.filter(Expense.date >= datetime.strptime(date_from, '%Y-%m-%d').date())
    if date_to:
        query = query.filter(Expense.date <= datetime.strptime(date_to, '%Y-%m-%d').date())

    expenses = query.order_by(Expense.date.desc()).all()

    # Get all unique categories for the filter dropdown
    all_categories = db.session.query(Expense.category).distinct().all()
    categories = [c[0] for c in all_categories]

    total = sum(e.amount for e in expenses)

    return render_template('index.html',
                           expenses=expenses,
                           categories=categories,
                           total=total,
                           selected_category=category_filter,
                           date_from=date_from,
                           date_to=date_to)


@app.route('/add', methods=['GET', 'POST'])
def add_expense():
    """Add a new expense entry."""
    if request.method == 'POST':
        try:
            amount   = float(request.form['amount'])
            category = request.form['category'].strip()
            note     = request.form.get('note', '').strip()
            date_str = request.form['date']
            expense_date = datetime.strptime(date_str, '%Y-%m-%d').date()

            # Validation
            if amount <= 0:
                flash('Amount must be greater than 0!', 'error')
                return redirect(url_for('add_expense'))
            if not category:
                flash('Category is required!', 'error')
                return redirect(url_for('add_expense'))

            new_expense = Expense(
                amount=amount,
                category=category,
                date=expense_date,
                note=note
            )
            db.session.add(new_expense)
            db.session.commit()
            flash('Expense added successfully!', 'success')
            return redirect(url_for('index'))

        except ValueError:
            flash('Invalid amount or date format!', 'error')
            return redirect(url_for('add_expense'))

    return render_template('add_expense.html', today=date.today().isoformat())


@app.route('/delete/<int:expense_id>', methods=['POST'])
def delete_expense(expense_id):
    """Delete an expense by its ID."""
    expense = Expense.query.get_or_404(expense_id)
    db.session.delete(expense)
    db.session.commit()
    flash('Expense deleted.', 'info')
    return redirect(url_for('index'))


@app.route('/dashboard')
def dashboard():
    """
    Dashboard page showing:
    - Total spent this month
    - Spending breakdown by category (data sent to Chart.js)
    """
    today = date.today()

    # Calculate total spent this month
    this_month_expenses = Expense.query.filter(
        db.extract('month', Expense.date) == today.month,
        db.extract('year',  Expense.date) == today.year
    ).all()
    total_this_month = sum(e.amount for e in this_month_expenses)

    # Spending by category (all time) — for the pie/bar chart
    category_data = db.session.query(
        Expense.category,
        db.func.sum(Expense.amount).label('total')
    ).group_by(Expense.category).all()

    chart_labels  = [row.category for row in category_data]
    chart_amounts = [round(row.total, 2) for row in category_data]

    # Monthly trend — last 6 months totals
    monthly_data = db.session.query(
        db.func.strftime('%Y-%m', Expense.date).label('month'),
        db.func.sum(Expense.amount).label('total')
    ).group_by('month').order_by('month').limit(6).all()

    monthly_labels  = [row.month for row in monthly_data]
    monthly_amounts = [round(row.total, 2) for row in monthly_data]

    # Total all-time
    total_all = db.session.query(db.func.sum(Expense.amount)).scalar() or 0

    return render_template('dashboard.html',
                           total_this_month=round(total_this_month, 2),
                           total_all=round(total_all, 2),
                           chart_labels=chart_labels,
                           chart_amounts=chart_amounts,
                           monthly_labels=monthly_labels,
                           monthly_amounts=monthly_amounts,
                           expense_count=len(this_month_expenses))


@app.route('/export')
def export_csv():
    """Export all expenses as a downloadable CSV file."""
    expenses = Expense.query.order_by(Expense.date.desc()).all()

    # Build CSV in memory
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(['ID', 'Amount (PKR)', 'Category', 'Date', 'Note'])

    for e in expenses:
        writer.writerow([e.id, e.amount, e.category, e.date.isoformat(), e.note or ''])

    # Create response with CSV download headers
    response = make_response(output.getvalue())
    response.headers['Content-Disposition'] = 'attachment; filename=expenses.csv'
    response.headers['Content-Type'] = 'text/csv'
    return response


# ─── App Init ─────────────────────────────────────────────────────────────────
with app.app_context():
    db.create_all()  # Create tables if they don't exist

if __name__ == '__main__':
    app.run(debug=True)
