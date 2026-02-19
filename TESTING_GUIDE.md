# Testing Guide

## Quick Start Testing

### 1. Start the Application

```bash
# Activate virtual environment
.\venv\Scripts\Activate.ps1  # Windows
# or
source venv/bin/activate  # macOS/Linux

# Run the application
python run.py
```

### 2. Test Worker Registration and Income Management

1. **Register a Worker**
   - Navigate to: `http://127.0.0.1:5000/auth/register`
   - Name: John Doe
   - Email: john@example.com
   - Role: Select "Gig Worker"
   - Password: test123
   - Click "Register"

2. **Login**
   - Navigate to: `http://127.0.0.1:5000/auth/login`
   - Email: john@example.com
   - Password: test123
   - Click "Login"
   - Should redirect to worker dashboard

3. **Add Income Records**
   - Click "Add Income" button
   - Add multiple months:
     - Month: January, Year: 2024, Amount: 3000
     - Month: February, Year: 2024, Amount: 3500
     - Month: March, Year: 2024, Amount: 2800
     - Month: April, Year: 2024, Amount: 4000
     - Month: May, Year: 2024, Amount: 3200

4. **Verify Statistics**
   - Mean Income: Should show ~$3,300
   - Standard Deviation: Should show ~$450
   - Volatility: Should show ~13-15% (Low Risk)
   - Risk Category: Should show "Low" with green badge
   - Loan Eligibility: Should show $50,000

5. **Test Chart**
   - Scroll down to see income trend chart
   - Chart should show 5 data points
   - Hover over points to see values

6. **Test Income Drop Simulation**
   - Click "Simulate Drop" button on any income record
   - Modal should show:
     - Original amount
     - 30% drop amount
     - New amount after drop

7. **Test Delete Income**
   - Click "Delete" button on an income record
   - Confirm deletion
   - Record should be removed
   - Statistics should update

### 3. Test Bank Dashboard

1. **Register as Bank**
   - Navigate to: `http://127.0.0.1:5000/auth/register`
   - Name: Bank Admin
   - Email: bank@example.com
   - Role: Select "Bank Representative"
   - Password: bank123
   - Click "Register"

2. **Login as Bank**
   - Navigate to: `http://127.0.0.1:5000/auth/login`
   - Email: bank@example.com
   - Password: bank123
   - Click "Login"
   - Should redirect to bank dashboard

3. **View Workers**
   - Should see John Doe listed
   - Should see:
     - Income Records: 5 months
     - Average Income: ~$3,300
     - Volatility: ~13-15%
     - Risk Level: Low (green badge)
     - Suggested Loan: $50,000

4. **Test Approve/Reject**
   - Click "Approve" button
   - Should see success message
   - Click "Reject" button
   - Should see info message

### 4. Test Access Control

1. **Worker Accessing Bank Pages**
   - Login as worker (john@example.com)
   - Try to access: `http://127.0.0.1:5000/bank/dashboard`
   - Should redirect to worker dashboard with error message

2. **Bank Accessing Worker Pages**
   - Login as bank (bank@example.com)
   - Try to access: `http://127.0.0.1:5000/worker/dashboard`
   - Should redirect to bank dashboard with error message

### 5. Test Edge Cases

1. **Add Duplicate Month/Year**
   - Try to add income for same month/year twice
   - Should show error message

2. **Delete All Income**
   - Delete all income records
   - Dashboard should show "Get Started!" message
   - Statistics should show zeros or N/A

3. **Invalid Input**
   - Try to add income with negative amount
   - Try to add income with invalid month (13)
   - Should show validation errors

4. **Logout**
   - Click logout
   - Should redirect to login page
   - Try to access dashboard directly
   - Should redirect to login page

## Expected Results

### Low Risk Example
- Incomes: $3000, $3500, $2800, $4000, $3200
- Mean: ~$3,300
- Std Dev: ~$450
- Volatility: ~13-15%
- Risk: Low (Green)
- Loan: $50,000

### Medium Risk Example
- Incomes: $2000, $5000, $1500, $4500, $1800
- Mean: ~$2,960
- Std Dev: ~$1,650
- Volatility: ~55%
- Risk: High (Red)
- Loan: $10,000

### High Risk Example
- Incomes: $1000, $6000, $500, $5500, $800
- Mean: ~$3,560
- Std Dev: ~$2,600
- Volatility: ~73%
- Risk: High (Red)
- Loan: $10,000

## Troubleshooting

### Database Issues
- Delete `database.db` file
- Restart application
- Database will be recreated

### Import Errors
- Ensure virtual environment is activated
- Run: `pip install -r requirements.txt`

### Port Already in Use
- Change port in `run.py` or set `FLASK_PORT` environment variable
- Or kill process using port 5000

### Chart Not Displaying
- Check browser console for errors
- Ensure Chart.js CDN is loading
- Check that income data exists

