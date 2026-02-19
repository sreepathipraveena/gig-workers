# Real-Time Income Volatility Risk Scoring for Gig Workers

A complete full-stack web application for calculating and visualizing income volatility risk scores for gig workers. Banks can review worker applications and make loan decisions based on income stability metrics.

## 🚀 Features

### Worker Dashboard
- ✅ Add income records (month/year/amount)
- ✅ View income table with delete functionality
- ✅ Calculate and display:
  - Mean income
  - Standard deviation
  - Volatility percentage
- ✅ Risk category classification:
  - **Low Risk** (<20% volatility) → Green
  - **Medium Risk** (20-40% volatility) → Orange
  - **High Risk** (≥40% volatility) → Red
- ✅ Loan eligibility display:
  - Low → $50,000
  - Medium → $25,000
  - High → $10,000
- ✅ Interactive income trend chart using Chart.js
- ✅ Risk explanation section
- ✅ Income drop simulation (30% drop scenario)

### Bank Dashboard
- ✅ View all registered workers
- ✅ Display worker statistics:
  - Average income
  - Volatility percentage
  - Risk level (color-coded)
  - Suggested loan amount
- ✅ Mock approve/reject loan buttons
- ✅ Risk category guide

### Authentication
- ✅ User registration with role selection (Worker/Bank)
- ✅ Email-based login
- ✅ Role-based access control
- ✅ Session management

## 🛠️ Tech Stack

- **Backend**: Flask (Python)
- **Database**: SQLite with SQLAlchemy
- **Frontend**: HTML, Bootstrap 5, Jinja2 templates
- **Charts**: Chart.js
- **Authentication**: Flask-Login with session-based authentication

## 📁 Project Structure

```
income_risk_app/
│
├── run.py                 # Application entry point
├── config.py              # Configuration settings
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── .gitignore            # Git ignore file
│
├── app/
│   ├── __init__.py       # Flask app factory
│   ├── models.py         # SQLAlchemy models (User, Income)
│   ├── utils.py          # Utility functions (calculations)
│   │
│   ├── auth/             # Authentication blueprint
│   │   ├── __init__.py
│   │   └── routes.py    # Login, register, logout routes
│   │
│   ├── worker/          # Worker blueprint
│   │   ├── __init__.py
│   │   └── routes.py    # Dashboard, add/delete income, simulation
│   │
│   ├── bank/            # Bank blueprint
│   │   ├── __init__.py
│   │   └── routes.py    # Dashboard, approve/reject loans
│   │
│   ├── templates/       # Jinja2 templates
│   │   ├── base.html    # Base template
│   │   ├── auth/
│   │   │   ├── login.html
│   │   │   └── register.html
│   │   ├── worker/
│   │   │   ├── dashboard.html
│   │   │   └── add_income.html
│   │   └── bank/
│   │       ├── dashboard.html
│   │       └── accounts.html
│   │
│   └── static/          # Static files
│       ├── css/
│       │   └── style.css
│       ├── js/
│       └── img/
│
└── database.db          # SQLite database (created automatically)
```

## 📦 Setup Instructions

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Step 1: Create Virtual Environment

**Windows:**
```powershell
# Navigate to project directory
cd "C:\gig worker"

# Create virtual environment
python -m venv venv

# Activate virtual environment
.\venv\Scripts\Activate.ps1
```

**macOS/Linux:**
```bash
# Navigate to project directory
cd income_risk_app

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate
```

### Step 2: Install Dependencies

After activating the virtual environment:

```bash
pip install -r requirements.txt
```

This will install:
- Flask 3.0.0
- Flask-SQLAlchemy 3.1.1
- Flask-Login 0.6.3
- Werkzeug 3.0.1
- python-dotenv 1.0.0

### Step 3: Run the Application

```bash
python run.py
```

The application will be available at `http://127.0.0.1:5000`

### Step 4: Deactivate Virtual Environment (when done)

```bash
deactivate
```

## 🗄️ Database

The SQLite database (`database.db`) is created automatically on first run. It includes:

- **User**: id, name, email, password_hash, role, created_at
- **Income**: id, user_id, amount, month, year, created_at

## 🧪 Testing Instructions

### Test Worker Flow

1. **Register as Worker**
   - Go to `http://127.0.0.1:5000/auth/register`
   - Select "Gig Worker" role
   - Fill in name, email, password
   - Click "Register"

2. **Login**
   - Go to `http://127.0.0.1:5000/auth/login`
   - Enter email and password
   - You'll be redirected to worker dashboard

3. **Add Income Records**
   - Click "Add Income" button
   - Add at least 3-4 months of income data
   - Example:
     - January 2024: $3000
     - February 2024: $3500
     - March 2024: $2800
     - April 2024: $4000

4. **View Statistics**
   - Dashboard will show:
     - Mean income
     - Standard deviation
     - Volatility percentage
     - Risk category (color-coded)
     - Loan eligibility

5. **View Chart**
   - Scroll down to see income trend chart
   - Chart shows monthly income over time

6. **Test Income Drop Simulation**
   - Click "Simulate Drop" button on any income record
   - See what happens with a 30% income drop

### Test Bank Flow

1. **Register as Bank**
   - Go to `http://127.0.0.1:5000/auth/register`
   - Select "Bank Representative" role
   - Fill in details and register

2. **Login as Bank**
   - Login with bank credentials
   - Redirected to bank dashboard

3. **View Workers**
   - See all registered workers
   - View their statistics and risk levels
   - See suggested loan amounts

4. **Approve/Reject Loans**
   - Click "Approve" or "Reject" buttons
   - See flash messages confirming action

### Test Calculations

**Example Calculation:**
- Income records: $3000, $3500, $2800, $4000
- Mean: $3,325.00
- Std Dev: $516.40
- Volatility: (516.40 / 3325.00) × 100 = 15.53%
- Risk Category: Low (< 20%)
- Loan Eligibility: $50,000

## 📊 Risk Calculation Formula

```
Volatility = (Standard Deviation / Mean Income) × 100

Risk Categories:
- Low Risk: Volatility < 20%
- Medium Risk: 20% ≤ Volatility < 40%
- High Risk: Volatility ≥ 40%
```

## 🎨 UI Features

- **Responsive Design**: Works on desktop, tablet, and mobile
- **Color Coding**:
  - 🟢 Green: Low risk
  - 🟠 Orange: Medium risk
  - 🔴 Red: High risk
- **Bootstrap 5**: Modern, clean interface
- **Chart.js**: Interactive income visualization
- **Flash Messages**: User feedback for all actions

## 🔒 Security Features

- Password hashing using Werkzeug
- Session-based authentication
- Role-based access control
- SQL injection protection (SQLAlchemy ORM)
- CSRF protection (Flask built-in)

## 🐛 Error Handling

The application includes:
- Form validation
- Database error handling
- User-friendly error messages
- Input sanitization

## 📝 Code Structure

- **Modular Design**: Blueprints for separation of concerns
- **Utility Functions**: Reusable calculation functions
- **Clean Code**: Well-commented, beginner-friendly
- **Best Practices**: Flask app factory pattern

## 🚀 Deployment Notes

For production deployment:

1. Set `SECRET_KEY` environment variable
2. Set `FLASK_DEBUG=False`
3. Use a production WSGI server (e.g., Gunicorn)
4. Use PostgreSQL instead of SQLite for better performance
5. Set up HTTPS
6. Configure proper session security settings

## 📄 License

This project is open source and available for educational purposes.

## 🤝 Contributing

Feel free to submit issues and enhancement requests!

## 📧 Support

For questions or issues, please check the code comments or create an issue in the repository.

---

**Built with ❤️ using Flask, Bootstrap 5, and Chart.js**
