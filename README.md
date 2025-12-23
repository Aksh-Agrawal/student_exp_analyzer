# 💰 Student Expense Tracker

A minimal, no-nonsense Flask application for tracking daily student expenses.

## Features

- ✅ Add expenses with amount, category, description, and date
- ✅ View all expenses in a sortable table
- ✅ See total spending and monthly summaries
- ✅ Category-wise spending breakdown
- ✅ Delete expenses
- ✅ Clean, student-friendly UI

## Tech Stack

- **Backend**: Flask
- **Database**: SQLite (via SQLAlchemy)
- **Frontend**: HTML + CSS (Jinja templates)
- **Single-user, local application**

## Installation & Setup

### 1. Install Dependencies

```bash
pip install flask flask-sqlalchemy
```

### 2. Run the Application

```bash
python app.py
```

### 3. Access the App

Open your browser and go to:

```
http://127.0.0.1:5000
```

## Project Structure

```
student_exp_analyzer/
│
├── app.py                  # Main Flask application
├── expenses.db             # SQLite database (auto-created)
├── templates/
│   ├── base.html          # Base template
│   ├── dashboard.html     # Main dashboard
│   └── add_expense.html   # Add expense form
└── static/
    └── style.css          # CSS styling
```

## Usage

### Adding an Expense

1. Click "Add Expense" in the navigation
2. Fill in:
   - **Amount** (required)
   - **Category** (Food, Travel, Rent, Study, Other)
   - **Description** (optional)
   - **Date** (defaults to today)
3. Click "Add Expense"

### Viewing Expenses

- The dashboard shows:
  - Total spending
  - Current month spending
  - Category-wise breakdown
  - Full expense list (latest first)

### Deleting an Expense

- Click "Delete" button next to any expense
- Confirm the deletion

## Database Schema

**expenses** table:

- `id` - Primary key
- `amount` - Float (required)
- `category` - String (required)
- `description` - String (optional)
- `date` - Date (required)

## Notes

- Database is created automatically on first run
- All data is stored locally in `expenses.db`
- No authentication required (single-user app)
- Clean, minimal UI focused on functionality

## What's NOT Included (By Design)

- User login/authentication
- Charts and visualizations
- Cloud deployment
- Multi-user support
- APIs

---

**MVP Complete** - Ready for daily use. Add features only when needed.
