from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
from sqlalchemy import func, extract

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///expenses.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# Database Model
class Expense(db.Model):
    __tablename__ = 'expenses'
    
    id = db.Column(db.Integer, primary_key=True)
    amount = db.Column(db.Float, nullable=False)
    category = db.Column(db.String(50), nullable=False)
    description = db.Column(db.String(200))
    date = db.Column(db.Date, nullable=False)
    
    def __repr__(self):
        return f'<Expense {self.id}: ${self.amount} - {self.category}>'

# Create database tables
with app.app_context():
    db.create_all()

# Routes
@app.route('/')
def dashboard():
    # Get category filter from query parameters
    selected_category = request.args.get('category')
    
    # Get expenses, filtered by category if specified
    if selected_category:
        expenses = Expense.query.filter_by(category=selected_category).order_by(Expense.date.desc()).all()
    else:
        expenses = Expense.query.order_by(Expense.date.desc()).all()
    
    # Calculate total spending
    total_spending = db.session.query(func.sum(Expense.amount)).scalar() or 0
    
    # Calculate category-wise spending
    category_summary = db.session.query(
        Expense.category,
        func.sum(Expense.amount).label('total')
    ).group_by(Expense.category).all()
    
    # Calculate current month spending
    current_month = datetime.now().month
    current_year = datetime.now().year
    monthly_total = db.session.query(func.sum(Expense.amount)).filter(
        extract('month', Expense.date) == current_month,
        extract('year', Expense.date) == current_year
    ).scalar() or 0
    
    return render_template('dashboard.html',
                         expenses=expenses,
                         total_spending=total_spending,
                         category_summary=category_summary,
                         monthly_total=monthly_total,
                         selected_category=selected_category)

@app.route('/add', methods=['GET', 'POST'])
def add_expense():
    if request.method == 'POST':
        # Get form data
        amount = float(request.form['amount'])
        category = request.form['category']
        description = request.form.get('description', '')
        date_str = request.form.get('date')
        
        # Parse date or use today
        if date_str:
            date = datetime.strptime(date_str, '%Y-%m-%d').date()
        else:
            date = datetime.now().date()
        
        # Create new expense
        new_expense = Expense(
            amount=amount,
            category=category,
            description=description,
            date=date
        )
        
        # Add to database
        db.session.add(new_expense)
        db.session.commit()
        
        return redirect(url_for('dashboard'))
    
    # GET request - show form
    return render_template('add_expense.html', today=datetime.now().strftime('%Y-%m-%d'))

@app.route('/delete/<int:id>', methods=['POST'])
def delete_expense(id):
    expense = Expense.query.get_or_404(id)
    db.session.delete(expense)
    db.session.commit()
    return redirect(url_for('dashboard'))

if __name__ == '__main__':
    app.run(debug=True)
