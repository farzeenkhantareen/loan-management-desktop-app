# Loan Management System (Python Version)

A complete desktop application for managing loan systems, installments, and customer information.

## Features

✅ **Customer Management**
- Register unlimited customers
- Store customer photos and CNIC images
- Search by name, phone, or CNIC
- Edit customer information

✅ **Loan Management**
- Create loan plans for products
- Auto-calculate monthly installments
- Support for interest rates
- Flexible loan duration (1-36 months)
- Automatic installment schedule generation

✅ **Installment Tracking**
- View detailed installment schedules
- Mark payments as paid
- Track payment history
- Automatic calculation of remaining balance

✅ **Payment Management**
- Record payment dates
- Track overdue payments
- Payment notifications
- Payment history

✅ **Reports & Analytics**
- Active loans report
- Overdue payments report
- Revenue statistics
- Customer analytics
- Export to Excel

✅ **Security**
- User authentication (Admin/Employee roles)
- Role-based access control
- Audit logging
- Database backup functionality

## System Requirements

- **Python**: 3.8 or higher
- **Operating System**: Windows, macOS, or Linux
- **RAM**: 2GB minimum
- **Disk Space**: 500MB

## Installation & Setup

### Step 1: Install Python

Download Python from: https://www.python.org/downloads/

Make sure to check "Add Python to PATH" during installation.

### Step 2: Install Dependencies

Open Command Prompt/Terminal in the project directory and run:

```bash
pip install -r requirements.txt
```

This will install:
- PyQt6 (GUI framework)
- Pillow (Image handling)
- openpyxl (Excel export)
- python-dateutil (Date utilities)

### Step 3: Run the Application

```bash
python main.py
```

The application will launch automatically.

## Default Credentials

**Admin Account:**
- Username: `admin`
- Password: `admin123`

**Employee Account:**
- Username: `employee`
- Password: `emp123`

## Project Structure

```
python_app/
├── main.py                          # Application entry point
├── requirements.txt                 # Python dependencies
├── README.md                        # This file
│
├── config/
│   ├── __init__.py
│   └── settings.py                  # Configuration & constants
│
├── database/
│   ├── __init__.py
│   ├── db_manager.py                # Database operations
│   ├── db_models.py                 # Database schema
│   └── loan_system.db               # SQLite database (auto-created)
│
├── ui/
│   ├── __init__.py
│   ├── main_window.py               # Main application window
│   ├── login_window.py              # Login screen
│   ├── dashboard.py                 # Dashboard
│   ├── customer_management.py       # Customer management
│   ├── customer_profile.py          # Customer profile
│   ├── loan_management.py           # Loan creation
│   ├── installment_management.py    # Installment tracking
│   ├── search_window.py             # Search functionality
│   ├── reports_window.py            # Reports & analytics
│   └── dialogs.py                   # Common dialogs
│
├── utils/
│   ├── __init__.py
│   ├── calculations.py              # Financial calculations
│   └── validators.py                # Input validation
│
└── services/
    └── __init__.py
```

## Usage Guide

### 1. Login
- Enter username and password
- Click LOGIN or press Enter
- You'll be directed to the Dashboard

### 2. Add a Customer
- Click "👥 Customers" in sidebar
- Click "➕ Add New Customer"
- Fill in customer details
- Click "Save"

### 3. Create a Loan Plan
- Click "📋 Create Loan" in sidebar
- Select customer from dropdown
- Enter product details
- Enter pricing information
- Set loan duration (in months)
- System automatically calculates monthly installment
- Click "✓ Create Loan Plan"

### 4. Track Installments
- Click "📅 Installments" in sidebar
- View all installments or filter by status
- Click "Mark Paid" to record payment
- View overdue payments

### 5. View Customer Profile
- Click "👥 Customers"
- Find customer in list
- Click "👁️" button to view profile
- View all loans and installments

### 6. Search Customers
- Click "🔍 Search" in sidebar
- Enter search term (name, phone, or CNIC)
- View matching customers

### 7. Generate Reports
- Click "📈 Reports" in sidebar
- View different report tabs
- Export to Excel using "📊 Export to Excel"

### 8. Backup Database
- Click "💾 Backup Database" at the bottom of sidebar
- Database will be backed up automatically

## Database Schema

### Users Table
```sql
user_id, username, password, role, full_name, created_at
```

### Customers Table
```sql
customer_id, name, father_name, phone, email, cnic, 
address, photo_path, cnic_image_path, created_at, updated_at
```

### Loans Table
```sql
loan_id, customer_id, product_name, company, color, total_price,
advance_payment, remaining_balance, monthly_installment, 
duration_months, interest_rate, start_date, status, created_at
```

### Installments Table
```sql
installment_id, loan_id, installment_number, due_date, amount,
paid_status, paid_date, remaining_balance, created_at
```

### Payments Table
```sql
payment_id, installment_id, payment_date, amount_paid,
payment_method, notes, created_at
```

## Loan Calculation Example

**Product:** Samsung Galaxy A50

**Loan Details:**
- Total Price: Rs. 34,000
- Advance Payment: Rs. 8,000
- Interest Rate: 14%
- Duration: 6 months

**Calculation:**
```
Remaining Balance = 34,000 - 8,000 = 26,000
With Interest = 26,000 × (1 + 0.14) = 29,640
Monthly Installment = 29,640 ÷ 6 = 4,940
```

**Installment Schedule:** System auto-generates 6 records with Rs. 4,940 each

## Configuration

Edit `config/settings.py` to customize:

- Default interest rate
- Maximum/minimum loan duration
- Currency symbol and decimal places
- File upload limits
- Database location
- Backup settings

## Troubleshooting

### Database Errors
- Delete `database/loan_system.db` to reset
- Application will recreate it on next startup

### Missing Dependencies
```bash
pip install --upgrade -r requirements.txt
```

### Port Already in Use
- Application runs locally, no port issues

### Screen Resolution Issues
- Minimum window size: 1000×700
- Adjust by resizing the window

## Building Executable (.EXE)

To create a Windows executable:

```bash
pip install pyinstaller
pyinstaller --onefile --windowed --name "LoanManagementSystem" main.py
```

The .exe file will be in the `dist/` folder.

## Features Comparison

| Feature | Available |
|---------|-----------|
| Customer Registration | ✅ |
| Loan Creation | ✅ |
| Auto Installment Schedule | ✅ |
| Payment Tracking | ✅ |
| Reports | ✅ |
| Excel Export | ✅ |
| Database Backup | ✅ |
| User Authentication | ✅ |
| Notification System | ✅ |
| Photo Upload | ✅ (future) |

## API Reference

### DatabaseManager Class

**authenticate_user(username, password)**
- Authenticates user login

**add_customer(name, father_name, phone, email, cnic, address, ...)**
- Adds new customer

**create_loan(customer_id, product_name, company, ...)**
- Creates loan plan

**get_loan_installments(loan_id)**
- Retrieves all installments for a loan

**mark_installment_paid(installment_id, paid_date, amount_paid)**
- Marks installment as paid

**get_dashboard_stats()**
- Returns statistics for dashboard

For more details, see docstrings in `database/db_manager.py`

## Support & Documentation

For detailed usage instructions, see:
- `SETUP_GUIDE.md` - Setup instructions
- `USER_MANUAL.md` - User guide
- `DATABASE_SCHEMA.md` - Database details

## License

This software is proprietary to the organization.

## Version History

**v1.0.0** (Initial Release)
- Complete loan management system
- All core features implemented
- Production ready

## Contact

For issues or feature requests, contact support.

---

**Last Updated:** January 2024
**Status:** Production Ready ✅
