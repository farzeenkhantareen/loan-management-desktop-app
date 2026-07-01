"""
Loan Management Widget
"""

from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit,
                             QComboBox, QPushButton, QSpinBox, QDoubleSpinBox,
                             QMessageBox, QDateEdit)
from PyQt6.QtCore import Qt, QDate
from PyQt6.QtGui import QFont
from database.db_manager import DatabaseManager
from datetime import datetime, timedelta


class LoanManagementWidget(QWidget):
    """Loan management widget"""
    
    def __init__(self, main_window):
        super().__init__()
        self.main_window = main_window
        self.db = DatabaseManager()
        self.init_ui()
    
    def init_ui(self):
        """Initialize UI"""
        layout = QVBoxLayout()
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)
        
        # Title
        title_label = QLabel("Create Loan Plan")
        title_label.setFont(QFont("Arial", 20, QFont.Weight.Bold))
        layout.addWidget(title_label)
        
        # Form layout
        form_layout = QVBoxLayout()
        form_layout.setSpacing(15)
        
        # Customer selection
        cust_label = QLabel("Select Customer:")
        cust_label.setFont(QFont("Arial", 10, QFont.Weight.Bold))
        form_layout.addWidget(cust_label)
        
        self.customer_combo = QComboBox()
        self.customer_combo.setMinimumHeight(35)
        self.load_customers()
        form_layout.addWidget(self.customer_combo)
        
        # Product info
        prod_label = QLabel("Product Information:")
        prod_label.setFont(QFont("Arial", 10, QFont.Weight.Bold))
        form_layout.addWidget(prod_label)
        
        # Product name
        form_layout.addWidget(QLabel("Product Name:"))
        self.product_name = QLineEdit()
        self.product_name.setMinimumHeight(35)
        form_layout.addWidget(self.product_name)
        
        # Company
        form_layout.addWidget(QLabel("Company/Brand:"))
        self.company = QLineEdit()
        self.company.setMinimumHeight(35)
        form_layout.addWidget(self.company)
        
        # Color
        form_layout.addWidget(QLabel("Color:"))
        self.color = QLineEdit()
        self.color.setMinimumHeight(35)
        form_layout.addWidget(self.color)
        
        # Pricing
        pricing_label = QLabel("Pricing Information:")
        pricing_label.setFont(QFont("Arial", 10, QFont.Weight.Bold))
        form_layout.addWidget(pricing_label)
        
        form_layout.addWidget(QLabel("Total Price (Rs):"))
        self.total_price = QDoubleSpinBox()
        self.total_price.setMaximum(10000000)
        self.total_price.setMinimumHeight(35)
        self.total_price.valueChanged.connect(self.calculate_installment)
        form_layout.addWidget(self.total_price)
        
        form_layout.addWidget(QLabel("Advance Payment (Rs):"))
        self.advance_payment = QDoubleSpinBox()
        self.advance_payment.setMaximum(10000000)
        self.advance_payment.setMinimumHeight(35)
        self.advance_payment.valueChanged.connect(self.calculate_installment)
        form_layout.addWidget(self.advance_payment)
        
        form_layout.addWidget(QLabel("Interest Rate (%):"))
        self.interest_rate = QDoubleSpinBox()
        self.interest_rate.setValue(14.0)
        self.interest_rate.setMinimumHeight(35)
        self.interest_rate.valueChanged.connect(self.calculate_installment)
        form_layout.addWidget(self.interest_rate)
        
        # Loan settings
        settings_label = QLabel("Loan Settings:")
        settings_label.setFont(QFont("Arial", 10, QFont.Weight.Bold))
        form_layout.addWidget(settings_label)
        
        form_layout.addWidget(QLabel("Duration (Months):"))
        self.duration = QSpinBox()
        self.duration.setMinimum(1)
        self.duration.setMaximum(36)
        self.duration.setValue(6)
        self.duration.setMinimumHeight(35)
        self.duration.valueChanged.connect(self.calculate_installment)
        form_layout.addWidget(self.duration)
        
        form_layout.addWidget(QLabel("Start Date:"))
        self.start_date = QDateEdit()
        self.start_date.setDate(QDate.currentDate())
        self.start_date.setMinimumHeight(35)
        form_layout.addWidget(self.start_date)
        
        # Calculation display
        form_layout.addWidget(QLabel("Calculated Monthly Installment (Rs):"))
        self.monthly_display = QLineEdit()
        self.monthly_display.setReadOnly(True)
        self.monthly_display.setMinimumHeight(35)
        self.monthly_display.setStyleSheet("""
            QLineEdit {
                background-color: #ecf0f1;
                font-weight: bold;
                font-size: 12px;
                color: #27ae60;
            }
        """)
        form_layout.addWidget(self.monthly_display)
        
        layout.addLayout(form_layout)
        
        # Buttons
        layout.addSpacing(20)
        buttons_layout = QHBoxLayout()
        
        create_btn = QPushButton("✓ Create Loan Plan")
        create_btn.setMinimumHeight(45)
        create_btn.setFont(QFont("Arial", 11, QFont.Weight.Bold))
        create_btn.setStyleSheet("""
            QPushButton {
                background-color: #27ae60;
                color: white;
                border: none;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #229954;
            }
        """)
        create_btn.clicked.connect(self.create_loan)
        buttons_layout.addWidget(create_btn)
        
        reset_btn = QPushButton("↻ Reset")
        reset_btn.setMinimumHeight(45)
        reset_btn.clicked.connect(self.reset_form)
        buttons_layout.addWidget(reset_btn)
        
        layout.addLayout(buttons_layout)
        layout.addStretch()
        
        self.setLayout(layout)
    
    def load_customers(self):
        """Load customers into combo box"""
        customers = self.db.get_all_customers()
        self.customer_combo.clear()
        
        for customer in customers:
            display_text = f"{customer['name']} ({customer['phone']})"
            self.customer_combo.addItem(display_text, customer['customer_id'])
    
    def calculate_installment(self):
        """Calculate monthly installment"""
        total = self.total_price.value()
        advance = self.advance_payment.value()
        duration = self.duration.value()
        interest_rate = self.interest_rate.value() / 100
        
        if total > 0 and duration > 0:
            remaining = total - advance
            # Apply interest
            with_interest = remaining * (1 + interest_rate)
            monthly = with_interest / duration
            
            self.monthly_display.setText(f"{monthly:,.2f}")
        else:
            self.monthly_display.setText("0.00")
    
    def create_loan(self):
        """Create loan plan"""
        if self.customer_combo.currentIndex() < 0:
            QMessageBox.warning(self, "Error", "Please select a customer")
            return
        
        # Get values
        customer_id = self.customer_combo.currentData()
        product_name = self.product_name.text().strip()
        company = self.company.text().strip()
        color = self.color.text().strip()
        total_price = self.total_price.value()
        advance_payment = self.advance_payment.value()
        interest_rate = self.interest_rate.value() / 100
        duration = self.duration.value()
        start_date = self.start_date.date().toString(Qt.DateFormat.ISODate)
        
        # Validation
        if not product_name or total_price <= 0:
            QMessageBox.warning(self, "Validation Error", 
                               "Product name and total price are required!")
            return
        
        # Calculate
        remaining_balance = total_price - advance_payment
        with_interest = remaining_balance * (1 + interest_rate)
        monthly_installment = with_interest / duration
        
        # Create loan
        loan_id = self.db.create_loan(
            customer_id=customer_id,
            product_name=product_name,
            company=company,
            color=color,
            total_price=total_price,
            advance_payment=advance_payment,
            remaining_balance=with_interest,
            monthly_installment=monthly_installment,
            duration_months=duration,
            interest_rate=interest_rate,
            start_date=start_date
        )
        
        if loan_id:
            # Create installment schedule
            current_date = datetime.strptime(start_date, "%Y-%m-%d")
            remaining = with_interest
            
            for i in range(1, duration + 1):
                due_date = (current_date + timedelta(days=30*i)).strftime("%Y-%m-%d")
                inst_amount = monthly_installment
                remaining -= inst_amount
                
                self.db.add_installment(
                    loan_id=loan_id,
                    installment_number=i,
                    due_date=due_date,
                    amount=inst_amount,
                    remaining_balance=max(0, remaining)
                )
            
            QMessageBox.information(self, "Success",
                                  f"Loan created successfully!\nLoan ID: {loan_id}\n"
                                  f"Monthly Installment: Rs. {monthly_installment:,.2f}")
            self.reset_form()
        else:
            QMessageBox.warning(self, "Error", "Failed to create loan")
    
    def reset_form(self):
        """Reset form fields"""
        self.product_name.clear()
        self.company.clear()
        self.color.clear()
        self.total_price.setValue(0)
        self.advance_payment.setValue(0)
        self.interest_rate.setValue(14.0)
        self.duration.setValue(6)
        self.start_date.setDate(QDate.currentDate())
        self.monthly_display.setText("0.00")
