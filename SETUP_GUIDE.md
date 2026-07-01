# Setup Guide - Loan Management System (Python)

## Complete Step-by-Step Setup Instructions

### Prerequisites

Before you start, ensure you have:
- A Windows, macOS, or Linux computer
- Administrator access (for installation)
- Internet connection (for downloading dependencies)
- At least 500MB free disk space

---

## Step 1: Install Python (5-10 minutes)

### Windows:
1. Go to https://www.python.org/downloads/
2. Click "Download Python 3.11" (or latest version)
3. Run the installer
4. ⚠️ **IMPORTANT:** Check the box "Add Python to PATH"
5. Click "Install Now"
6. Wait for installation to complete

### macOS:
```bash
# Install using Homebrew
brew install python3
```

### Linux (Ubuntu/Debian):
```bash
sudo apt-get update
sudo apt-get install python3 python3-pip
```

---

## Step 2: Verify Python Installation (1 minute)

Open Command Prompt/Terminal and run:

```bash
python --version
```

You should see: `Python 3.8.0` or higher

---

## Step 3: Navigate to Project Directory

Open Command Prompt/Terminal and navigate to where you extracted the Python project:

```bash
cd path/to/python_app
```

Example for Windows:
```bash
cd C:\Users\YourName\Desktop\python_app
```

---

## Step 4: Install Required Dependencies (5-10 minutes)

Run this command:

```bash
pip install -r requirements.txt
```

This will install:
- **PyQt6** - GUI framework (5-6MB)
- **Pillow** - Image handling (10-15MB)
- **openpyxl** - Excel export (2-3MB)
- **python-dateutil** - Date utilities (1MB)
- **reportlab** - PDF generation (2-3MB)

**Wait for "Successfully installed" message**

---

## Step 5: Run the Application (1 minute)

Execute:

```bash
python main.py
```

The application should open automatically with a login window.

---

## Step 6: Login to Application (1 minute)

### First-Time Login:
- **Username:** admin
- **Password:** admin123

You'll see the Dashboard with:
- Total Customers (0)
- Active Loans (0)
- Due Today (0)
- Overdue Payments (0)

---

## Step 7: Test the System (5-10 minutes)

### A. Add a Customer:
1. Click "👥 Customers" in sidebar
2. Click "➕ Add New Customer"
3. Fill in details:
   - Name: John Doe
   - Father Name: Ahmed Doe
   - Phone: 03001234567
   - Email: john@example.com
   - CNIC: 34201-1234567-1
   - Address: Street 1, Karachi
4. Click "Save"

### B. Create a Loan:
1. Click "📋 Create Loan"
2. Select the customer you added
3. Fill in:
   - Product Name: Samsung S21
   - Company: Samsung
   - Color: Black
   - Total Price: 50000
   - Advance: 10000
   - Duration: 6 months
4. Click "✓ Create Loan Plan"
5. System will auto-create 6 installment records

### C. View Installments:
1. Click "📅 Installments"
2. You'll see the 6 installment records
3. Try marking one as "Paid"

---

## Troubleshooting

### Problem: "Python is not recognized"
**Solution:**
1. Uninstall Python
2. Reinstall and check "Add Python to PATH"
3. Restart Command Prompt
4. Try again

### Problem: "pip install fails"
**Solution:**
1. Try: `python -m pip install --upgrade pip`
2. Then: `pip install -r requirements.txt`

### Problem: "Module not found" error
**Solution:**
```bash
pip install --upgrade -r requirements.txt
```

### Problem: "Database locked" error
**Solution:**
1. Close all instances of the application
2. Delete `database/loan_system.db`
3. Restart the application

### Problem: Application won't start
**Solution:**
1. Ensure you're in correct directory: `cd python_app`
2. Verify Python is installed: `python --version`
3. Verify dependencies: `pip list` (should show PyQt6, Pillow, etc.)
4. Run again: `python main.py`

---

## Creating a Shortcut (Windows)

### Method 1: Desktop Shortcut
1. Right-click on desktop → New → Shortcut
2. Location: `C:\path\to\python_app\main.py`
3. Name: "Loan Management System"
4. Click Finish

### Method 2: Batch File
Create `run.bat` in the `python_app` folder:
```batch
@echo off
python main.py
pause
```

Double-click to run.

---

## Regular Maintenance

### Daily:
- Log in and check dashboard
- Review due payments
- Record any new installments

### Weekly:
- Backup database (click "💾 Backup Database")
- Generate reports

### Monthly:
- Export reports to Excel
- Archive old data

---

## Database Backup

**Manual Backup:**
1. Click "💾 Backup Database" in sidebar
2. File is saved to `backups/backup_YYYYMMDD_HHMMSS.db`

**Automatic Backup:**
- Enabled by default (check `config/settings.py`)

---

## Upgrading to Executable (.EXE)

To create a standalone Windows executable:

```bash
pip install pyinstaller
pyinstaller --onefile --windowed --icon=icon.ico main.py
```

The `.exe` file will be in the `dist/` folder.

---

## Important Notes

⚠️ **Security:**
- Change default passwords after first login
- Don't share credentials
- Regular database backups

⚠️ **Data:**
- Database stored in `database/loan_system.db`
- Regular backups recommended
- Keep backups in separate location

⚠️ **Performance:**
- Can handle thousands of records
- May slow down with very large databases
- Archive old data periodically

---

## Getting Help

If you encounter issues:

1. Check the Troubleshooting section above
2. Verify all dependencies are installed: `pip list`
3. Check database exists: `database/loan_system.db`
4. Contact system administrator

---

## Next Steps

After successful setup:

1. **User Management:** Change default passwords
2. **Customization:** Edit `config/settings.py` as needed
3. **Training:** Train staff on system usage
4. **Data Entry:** Start adding customers and loans
5. **Monitoring:** Regular report generation

---

## Configuration Files

**Main config:** `config/settings.py`
```python
APP_NAME = "Loan Management System"
DEFAULT_INTEREST_RATE = 0.14  # 14%
MAX_LOAN_DURATION = 36  # months
CURRENCY_SYMBOL = "Rs."
```

---

**Setup Complete!** ✅

You can now start using the system. For more help, see `README.md` and `USER_MANUAL.md`.
