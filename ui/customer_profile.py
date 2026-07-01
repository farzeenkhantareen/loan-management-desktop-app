"""
Customer Profile Widget
"""

from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
                             QTableWidget, QTableWidgetItem, QMessageBox)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont
from database.db_manager import DatabaseManager
from datetime import datetime


class CustomerProfileWidget(QWidget):
    """Customer profile widget"""
    
    def __init__(self, main_window):
        super().__init__()
        self.main_window = main_window
        self.db = DatabaseManager()
        self.customer = None
        self.init_ui()
    
    def init_ui(self):
        """Initialize UI"""
        layout = QVBoxLayout()
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)
        
        # Back button
        back_btn = QPushButton("← Back to Customers")
        back_btn.setMaximumWidth(150)
        back_btn.clicked.connect(self.main_window.show_customers)
        layout.addWidget(back_btn)
        
        # Title
        title_label = QLabel("Customer Profile")
        title_label.setFont(QFont("Arial", 20, QFont.Weight.Bold))
        layout.addWidget(title_label)
        
        # Customer info section
        info_label = QLabel("Customer Information")
        info_label.setFont(QFont("Arial", 12, QFont.Weight.Bold))
        layout.addWidget(info_label)
        
        self.info_frame = QWidget()
        self.info_layout = QVBoxLayout()
        self.info_frame.setLayout(self.info_layout)
        layout.addWidget(self.info_frame)
        
        # Loans section
        loans_label = QLabel("Loans")
        loans_label.setFont(QFont("Arial", 12, QFont.Weight.Bold))
        layout.addWidget(loans_label)
        
        self.loans_table = QTableWidget()
        self.loans_table.setColumnCount(6)
        self.loans_table.setHorizontalHeaderLabels([
            "Loan ID", "Product", "Total", "Advance", "Balance", "Status"
        ])
        self.loans_table.setMinimumHeight(150)
        layout.addWidget(self.loans_table)
        
        # Installments section
        installments_label = QLabel("Installments")
        installments_label.setFont(QFont("Arial", 12, QFont.Weight.Bold))
        layout.addWidget(installments_label)
        
        self.installments_table = QTableWidget()
        self.installments_table.setColumnCount(6)
        self.installments_table.setHorizontalHeaderLabels([
            "Installment #", "Due Date", "Amount", "Status", "Balance", "Action"
        ])
        self.installments_table.setMinimumHeight(250)
        layout.addWidget(self.installments_table)
        
        layout.addStretch()
        
        self.setLayout(layout)
    
    def load_customer(self, customer_id):
        """Load customer data"""
        self.customer = self.db.get_customer(customer_id)
        
        if not self.customer:
            QMessageBox.warning(self, "Error", "Customer not found")
            return
        
        # Clear previous info
        for i in reversed(range(self.info_layout.count())):
            self.info_layout.itemAt(i).widget().setParent(None)
        
        # Display customer info
        info_text = f"""
Name: {self.customer['name']}
Father Name: {self.customer.get('father_name', 'N/A')}
Phone: {self.customer['phone']}
Email: {self.customer.get('email', 'N/A')}
CNIC: {self.customer.get('cnic', 'N/A')}
Address: {self.customer.get('address', 'N/A')}
Registered: {self.customer.get('created_at', 'N/A')}
        """
        
        info_display = QLabel(info_text)
        info_display.setFont(QFont("Arial", 10))
        info_display.setStyleSheet("""
            QLabel {
                background-color: white;
                padding: 15px;
                border: 1px solid #bdc3c7;
                border-radius: 5px;
            }
        """)
        self.info_layout.addWidget(info_display)
        
        # Load loans
        self.load_loans(customer_id)
        
        # Load installments
        self.load_installments(customer_id)
    
    def load_loans(self, customer_id):
        """Load customer loans"""
        loans = self.db.get_customer_loans(customer_id)
        self.loans_table.setRowCount(0)
        
        for loan in loans:
            row = self.loans_table.rowCount()
            self.loans_table.insertRow(row)
            
            self.loans_table.setItem(row, 0, QTableWidgetItem(str(loan['loan_id'])))
            self.loans_table.setItem(row, 1, QTableWidgetItem(loan['product_name']))
            self.loans_table.setItem(row, 2, QTableWidgetItem(f"Rs. {loan['total_price']:,.2f}"))
            self.loans_table.setItem(row, 3, QTableWidgetItem(f"Rs. {loan['advance_payment']:,.2f}"))
            self.loans_table.setItem(row, 4, QTableWidgetItem(f"Rs. {loan['remaining_balance']:,.2f}"))
            self.loans_table.setItem(row, 5, QTableWidgetItem(loan.get('status', 'active')))
    
    def load_installments(self, customer_id):
        """Load customer installments"""
        loans = self.db.get_customer_loans(customer_id)
        self.installments_table.setRowCount(0)
        
        for loan in loans:
            installments = self.db.get_loan_installments(loan['loan_id'])
            
            for inst in installments:
                row = self.installments_table.rowCount()
                self.installments_table.insertRow(row)
                
                self.installments_table.setItem(row, 0, QTableWidgetItem(str(inst['installment_number'])))
                self.installments_table.setItem(row, 1, QTableWidgetItem(str(inst['due_date'])))
                self.installments_table.setItem(row, 2, QTableWidgetItem(f"Rs. {inst['amount']:,.2f}"))
                self.installments_table.setItem(row, 3, QTableWidgetItem(inst['paid_status']))
                self.installments_table.setItem(row, 4, QTableWidgetItem(f"Rs. {inst.get('remaining_balance', 0):,.2f}"))
                
                if inst['paid_status'] == 'unpaid':
                    pay_btn = QPushButton("Mark Paid")
                    pay_btn.setMaximumWidth(100)
                    pay_btn.clicked.connect(lambda checked, iid=inst['installment_id']: 
                                          self.mark_paid(iid))
                    self.installments_table.setCellWidget(row, 5, pay_btn)
                else:
                    status_label = QLabel("✓ Paid")
                    status_label.setFont(QFont("Arial", 9))
                    self.installments_table.setCellWidget(row, 5, status_label)
    
    def mark_paid(self, installment_id):
        """Mark installment as paid"""
        today = datetime.now().strftime("%Y-%m-%d")
        
        if self.db.mark_installment_paid(installment_id, today, 0):
            QMessageBox.information(self, "Success", "Installment marked as paid!")
            self.load_customer(self.customer['customer_id'])
        else:
            QMessageBox.warning(self, "Error", "Failed to mark installment as paid")
