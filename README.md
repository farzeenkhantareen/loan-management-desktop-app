# 📊 Loan Management System

[![Python Version](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python&logoColor=white)](https://www.python.org/)
[![GUI Framework](https://img.shields.io/badge/GUI-PyQt6-darkgreen?logo=qt&logoColor=white)](https://www.qt.io/)
[![Database](https://img.shields.io/badge/Database-SQLite-003B57?logo=sqlite&logoColor=white)](https://sqlite.org/)
[![License](https://img.shields.io/badge/License-Proprietary-red)](#license)

A modern, offline-first desktop application built with Python and PyQt6 for managing loan systems, installments, and customer profiles. Designed as a lightweight, user-friendly desktop dashboard for retail financing and credit management. Features automated interest calculations, customer record tracking with document/photo storage, and automatic SQLite database backups.

---

## ✨ Key Features

| Feature Area | Description |
| :--- | :--- |
| **👥 Customer Management** | Register customers with CNIC, photo/document uploads, father's name, and contact details. Search instantly by Name, Phone, or CNIC. |
| **📋 Loan Management** | Easily create structured loan plans. Customize product details, total price, down payment, monthly duration, and interest rates. |
| **📅 Installment Tracking** | Automatically generate monthly payment schedules. View statuses (Paid, Pending, Overdue) and record payments with a single click. |
| **📈 Reports & Analytics** | Real-time dashboards. Export active loans, overdue payments, and revenue analytics directly to Microsoft Excel files (`.xlsx`). |
| **💾 Automated Backups** | Create timestamped SQLite database backups directly from the sidebar. |
| **🔒 Role-Based Access** | Secure login system with distinct **Admin** and **Employee** privilege levels. |

---

## 🛠️ Technology Stack

- **Core Logic:** Python 3.8+
- **GUI Framework:** PyQt6 (Qt Widgets)
- **Database Layer:** SQLite 3 (self-configuring database)
- **Document Handling:** Pillow (image resizing & compression)
- **Export Formats:** OpenPyXL (Excel file generation)
- **Date Utilities:** Python Dateutil

---

## 🚀 Quick Start Guide

### 📋 Prerequisites
Ensure you have Python 3.8 or higher installed on your computer. Make sure to check **"Add Python to PATH"** during installation.

### 📥 Installation

1. **Clone the repository:**
   ```bash
   git clone git@github.com:farzeenkhantareen/loan-management-desktop-app.git
   cd loan-management-desktop-app
   ```

2. **Install all required dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application:**
   ```bash
   python main.py
   ```

---

## 🔑 Default Credentials

Use the following default accounts to access the system:

| Role | Username | Password | Permission Level |
| :--- | :--- | :--- | :--- |
| **System Administrator** | `admin` | `admin123` | Full dashboard, user control, reporting, and database settings |
| **Staff Member** | `employee` | `emp123` | Create loans, register customers, mark installments |

---

## 📂 Project Directory Structure

```
loan-management-desktop-app/
├── main.py                    # Application Entrypoint
├── requirements.txt           # Package Dependencies
├── README.md                  # Project Documentation
├── SETUP_GUIDE.md             # Administrator Setup Manual
├── USER_MANUAL.md             # User Quick-Start Guide
│
├── config/
│   └── settings.py            # Global Settings (Interest, terms, currencies)
│
├── database/
│   ├── db_manager.py          # Database queries & backups
│   └── db_models.py           # SQLite Schema & table definitions
│
├── ui/
│   ├── login_window.py        # Authenticate Window
│   ├── main_window.py         # Main Layout & Sidebar
│   ├── dashboard.py           # Statistics & Quick summaries
│   ├── customer_management.py # View & register customers
│   ├── customer_profile.py    # Detailed overview of a customer & active loans
│   ├── loan_management.py     # Loan term designer
│   ├── installment_management.py # Installment payments tracker
│   ├── search_window.py       # Global database search
│   ├── reports_window.py      # Charts, lists & Excel exports
│   └── dialogs.py             # Reusable UI widgets
│
└── utils/
    ├── calculations.py        # Financial formulas & interest calculations
    └── validators.py          # Form input validation (CNIC, phone format)
```

---

## 📊 Database Schema Summary

The database uses SQLite 3 and contains the following tables:

*   **Users:** `user_id`, `username`, `password`, `role`, `full_name`, `created_at`
*   **Customers:** `customer_id`, `name`, `father_name`, `phone`, `email`, `cnic`, `address`, `photo_path`, `cnic_image_path`
*   **Loans:** `loan_id`, `customer_id`, `product_name`, `total_price`, `advance_payment`, `remaining_balance`, `monthly_installment`, `duration_months`, `interest_rate`, `status`
*   **Installments:** `installment_id`, `loan_id`, `installment_number`, `due_date`, `amount`, `paid_status`, `paid_date`, `remaining_balance`
*   **Payments:** `payment_id`, `installment_id`, `payment_date`, `amount_paid`, `payment_method`, `notes`

---

## 📈 Financial Calculation Model

Below is an example calculation model executed by the system:

*   **Product Price:** Rs. 34,000
*   **Advance/Down Payment:** Rs. 8,000
*   **Interest Rate:** 14%
*   **Term Length:** 6 Months

$$\text{Remaining Principal} = 34,000 - 8,000 = 26,000$$
$$\text{Total to Repay (with Interest)} = 26,000 \times (1 + 0.14) = 29,640$$
$$\text{Monthly Installment} = 29,640 \div 6 = 4,940$$

---

## ⚙️ Configuration & Customization

Open [config/settings.py](file:///c:/Users/farze/Downloads/loan-management-desktop-application(2)/config/settings.py) to configure:
- Currency Symbol (`Rs.`, `$`, `€`, etc.)
- Default Interest Rates
- Minimum & Maximum Loan terms
- File upload directories & image file limits

---

## 📄 License

This software is proprietary to the organization. All rights reserved.

---

## ✉️ Support & Contact

For issues, bug reports, or custom modifications, please contact support.
