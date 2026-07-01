# User Manual - Loan Management System

Complete guide for using the Loan Management System.

## Table of Contents
1. [Getting Started](#getting-started)
2. [Dashboard](#dashboard)
3. [Customer Management](#customer-management)
4. [Loan Management](#loan-management)
5. [Installment Management](#installment-management)
6. [Reports](#reports)
7. [Tips & Tricks](#tips--tricks)

---

## Getting Started

### Login Process

1. Launch the application: `python main.py`
2. Enter credentials:
   - **Admin:** admin / admin123
   - **Employee:** employee / emp123
3. Click "LOGIN" or press Enter
4. You'll see the Dashboard

### Default Screen Layout

```
┌─────────────────────────────────────────────┐
│ Loan Management System                      │
├──────────────┬──────────────────────────────┤
│ SIDEBAR      │                              │
│              │     MAIN CONTENT AREA        │
│ Menu Items   │                              │
│              │ (Changes based on selection) │
│              │                              │
│              │                              │
└──────────────┴──────────────────────────────┘
```

---

## Dashboard

The Dashboard is your home screen with key metrics.

### Dashboard Display

Shows 4 main statistics:
1. **Total Customers** (blue) - Total registered customers
2. **Active Loans** (green) - Currently active loans
3. **Due Today** (orange) - Installments due today
4. **Overdue Payments** (red) - Past due payments

### Quick Actions

Available buttons:
- **➕ Add Customer** - Go to customer management
- **📋 Create Loan** - Create new loan plan
- **📅 View Installments** - View all installments
- **🔍 Search Customer** - Search for customer

### System Information

Shows current system status and quick statistics.

---

## Customer Management

### Adding a New Customer

**Steps:**

1. Click "👥 Customers" in sidebar
2. Click "➕ Add New Customer"
3. Fill in required fields:

   | Field | Required | Example |
   |-------|----------|---------|
   | Name | ✓ | Ahmed Khan |
   | Father Name | ✗ | Muhammad Khan |
   | Phone | ✓ | 03001234567 |
   | Email | ✗ | ahmed@example.com |
   | CNIC | ✗ | 34201-1234567-1 |
   | Address | ✗ | House 1, Street 5, Karachi |

4. Click "Save"
5. Success message appears with Customer ID

### Searching Customers

**Methods:**

1. **Quick Search:**
   - Use search box on "Customers" page
   - Type name, phone, or CNIC
   - Results show in real-time

2. **Advanced Search:**
   - Click "🔍 Search" in sidebar
   - Enter search term
   - Click "🔍 Search" button
   - View all matching results

### Viewing Customer Profile

**Steps:**

1. Go to "👥 Customers"
2. Find customer in list
3. Click "👁️" button
4. View complete profile with:
   - Personal information
   - All loans
   - All installments
   - Payment history

### Editing Customer

**Steps:**

1. Go to "👥 Customers"
2. Click "✏️" button next to customer
3. Update information
4. Click "Save"

### Contact Information

Keep customer information updated:
- Verify phone numbers are correct
- Keep address current
- Update CNIC as needed

---

## Loan Management

### Creating a Loan Plan

**Complete Example:**

```
Customer: Ahmed Khan (ID: 1)
Product: Samsung Galaxy S21
Company: Samsung
Color: Black
Total Price: Rs. 60,000
Advance Payment: Rs. 15,000
Interest Rate: 14% (default)
Duration: 6 months
Start Date: Today
```

**System Calculates:**
- Remaining: 45,000
- With Interest (14%): 51,300
- Monthly Installment: 8,550

**Steps:**

1. Click "📋 Create Loan" in sidebar
2. Select customer from dropdown
3. Fill in product details:
   - Product Name (required)
   - Company/Brand
   - Color
4. Enter pricing:
   - Total Price (required)
   - Advance Payment
   - Interest Rate (default: 14%)
5. Set loan duration (1-36 months)
6. System shows calculated monthly installment
7. Click "✓ Create Loan Plan"
8. Success message shows loan ID

### Loan Information

Each loan includes:
- **Loan ID:** Unique identifier
- **Customer:** Associated customer
- **Product:** Item being financed
- **Total Price:** Full product price
- **Advance:** Amount paid upfront
- **Remaining:** Balance to be paid
- **Monthly Installment:** Regular payment amount
- **Duration:** Number of months
- **Status:** Active/Closed

### Interest Rate Calculation

Default: 14% annual interest

**Example:**
```
Remaining Balance: Rs. 26,000
Interest Rate: 14%
Calculated: 26,000 × 1.14 = 29,640
Monthly (6 months): 29,640 ÷ 6 = 4,940 per month
```

---

## Installment Management

### Viewing Installments

**Access:**
1. Click "📅 Installments" in sidebar
2. View all installment records

**Table Columns:**
| Column | Meaning |
|--------|---------|
| ID | Installment ID |
| Customer | Customer name |
| Loan ID | Associated loan |
| Installment # | Payment number (1, 2, 3...) |
| Due Date | Payment due date |
| Amount | Payment amount |
| Status | Paid/Unpaid |
| Action | Mark as paid |

### Filtering Installments

**Options:**
- **All** - Show all installments
- **Unpaid Only** - Show unpaid installments
- **Overdue** - Show past due payments

### Marking Payment Received

**Steps:**

1. Find the unpaid installment
2. Click "Mark Paid" button
3. System records:
   - Payment date (today)
   - Paid status: Changed to "Paid"
   - Payment record created

### Payment Schedule

Installments are automatically created on loan creation:

**Example Schedule (6 months):**
```
Payment #1: Due on Feb 2024 - Rs. 4,940
Payment #2: Due on Mar 2024 - Rs. 4,940
Payment #3: Due on Apr 2024 - Rs. 4,940
Payment #4: Due on May 2024 - Rs. 4,940
Payment #5: Due on Jun 2024 - Rs. 4,940
Payment #6: Due on Jul 2024 - Rs. 4,940
────────────────────────────────────────
Total:                        Rs. 29,640
```

### Overdue Payments

**Identification:**
- Due Date < Today
- Status = Unpaid
- Highlighted in red

**Recovery:**
1. Go to "📅 Installments"
2. Click "Overdue" filter
3. Contact customer
4. Record payment when received

---

## Reports

### Accessing Reports

Click "📈 Reports" in sidebar

### Report Types

#### 1. Active Loans Tab
Shows all currently active loans:
- Loan ID
- Customer name
- Phone number
- Product name
- Total price
- Remaining balance
- Duration

**Use for:**
- Portfolio overview
- Customer contact info
- Outstanding amounts

#### 2. Overdue Payments Tab
Shows all past due payments:
- Installment ID
- Customer name
- Phone number
- Product
- Due date
- Amount
- Days overdue

**Use for:**
- Collection follow-up
- Priority payments
- Risk management

#### 3. Statistics Tab
Shows system statistics:
- Total Customers
- Active Loans
- Total Revenue (all payments received)
- Overdue Payments
- Due Today

### Exporting Reports

**Export to Excel:**

1. Go to "📈 Reports"
2. Click "📊 Export to Excel"
3. File saved as: `loan_report_YYYYMMDD_HHMMSS.xlsx`
4. File location: Application directory

**Excel File Contains:**
- All active loans
- Formatted headers
- Professional styling
- Ready to print or share

---

## Tips & Tricks

### Best Practices

1. **Daily Check-in:**
   - Review dashboard first thing
   - Note due payments
   - Contact customers if needed

2. **Customer Information:**
   - Keep phone numbers updated
   - Verify CNIC spelling
   - Note address changes

3. **Loan Creation:**
   - Double-check product details
   - Verify total price
   - Confirm customer selection

4. **Payment Recording:**
   - Record immediately when paid
   - Don't delay marking payments
   - Keep backup records

5. **Regular Reports:**
   - Generate weekly reports
   - Export important data
   - Archive historical data

### Keyboard Shortcuts

| Shortcut | Action |
|----------|--------|
| Enter | Submit login/search |
| Tab | Next field |
| Shift+Tab | Previous field |
| Ctrl+Q | Quit application |

### Common Tasks

**Task: Find all overdue payments from customer**
1. Click "🔍 Search"
2. Search for customer name
3. Click "View Profile"
4. Look at installments
5. Note any unpaid/overdue items

**Task: Generate monthly revenue report**
1. Click "📈 Reports"
2. Go to "Statistics" tab
3. Note "Total Revenue" amount
4. Click "📊 Export to Excel"
5. Share with management

**Task: Follow up on late payment**
1. Go to "📅 Installments"
2. Filter "Overdue"
3. Find customer in list
4. Click customer to call
5. Mark paid when received

### Troubleshooting Common Issues

**Q: System shows "Database locked"**
A: Close all instances and restart

**Q: Can't find a customer**
A: Use search function - try phone or CNIC

**Q: Installment amounts don't match**
A: Check interest rate setting in loan creation

**Q: Export failed**
A: Ensure openpyxl is installed: `pip install openpyxl`

---

## Security Tips

1. **Change Default Password:**
   - First login, change admin password
   - Use strong password (8+ characters)

2. **Never Share:**
   - Don't share login credentials
   - Keep backup copies secure

3. **Regular Backups:**
   - Click "💾 Backup Database" weekly
   - Store backups in safe location

4. **Data Privacy:**
   - Don't share customer information
   - Comply with privacy regulations

---

## Frequently Asked Questions

**Q: Can I edit a loan after creation?**
A: Not directly - contact administrator

**Q: What if I mark payment by mistake?**
A: Contact administrator to reverse

**Q: How many customers can system handle?**
A: Thousands - limited only by disk space

**Q: Can I delete customers?**
A: Not recommended - may affect reports

**Q: Is data backed up automatically?**
A: Yes, if enabled in settings

**Q: Can I export to PDF?**
A: Currently Excel only - feature coming soon

---

## Getting Help

If you encounter issues:

1. Check this manual
2. Verify all required fields are filled
3. Check internet connection (if needed)
4. Contact your system administrator

---

**Last Updated:** January 2024
**Version:** 1.0.0

For more technical details, see `README.md` and `SETUP_GUIDE.md`.
