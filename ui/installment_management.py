"""
Installment Management Widget
"""

from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
                             QTableWidget, QTableWidgetItem, QMessageBox, QComboBox)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont
from database.db_manager import DatabaseManager
from datetime import datetime


class InstallmentManagementWidget(QWidget):
    """Installment management widget"""
    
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
        title_label = QLabel("Installment Management")
        title_label.setFont(QFont("Arial", 20, QFont.Weight.Bold))
        layout.addWidget(title_label)
        
        # Filter buttons
        filter_layout = QHBoxLayout()
        
        all_btn = QPushButton("All")
        all_btn.clicked.connect(self.show_all_installments)
        filter_layout.addWidget(all_btn)
        
        unpaid_btn = QPushButton("Unpaid Only")
        unpaid_btn.clicked.connect(self.show_unpaid)
        filter_layout.addWidget(unpaid_btn)
        
        overdue_btn = QPushButton("Overdue")
        overdue_btn.setStyleSheet("""
            QPushButton {
                background-color: #e74c3c;
                color: white;
                border: none;
                border-radius: 3px;
            }
        """)
        overdue_btn.clicked.connect(self.show_overdue)
        filter_layout.addWidget(overdue_btn)
        
        filter_layout.addStretch()
        
        refresh_btn = QPushButton("🔄 Refresh")
        refresh_btn.clicked.connect(self.load_installments)
        filter_layout.addWidget(refresh_btn)
        
        layout.addLayout(filter_layout)
        
        # Table
        self.table = QTableWidget()
        self.table.setColumnCount(8)
        self.table.setHorizontalHeaderLabels([
            "ID", "Customer", "Loan ID", "Installment #", "Due Date", 
            "Amount", "Status", "Action"
        ])
        self.table.setMinimumHeight(500)
        layout.addWidget(self.table)
        
        layout.addStretch()
        
        self.setLayout(layout)
    
    def load_installments(self):
        """Load all installments"""
        loans = self.db.get_all_loans()
        self.populate_table(loans)
    
    def show_all_installments(self):
        """Show all installments"""
        self.load_installments()
    
    def show_unpaid(self):
        """Show unpaid installments"""
        loans = self.db.get_all_loans()
        self.table.setRowCount(0)
        
        for loan in loans:
            installments = self.db.get_loan_installments(loan['loan_id'])
            customer = self.db.get_customer(loan['customer_id'])
            
            for inst in installments:
                if inst['paid_status'] == 'unpaid':
                    self.add_table_row(customer, inst, loan['loan_id'])
    
    def show_overdue(self):
        """Show overdue installments"""
        overdue = self.db.get_overdue_installments()
        self.table.setRowCount(0)
        
        for inst in overdue:
            row = self.table.rowCount()
            self.table.insertRow(row)
            
            self.table.setItem(row, 0, QTableWidgetItem(str(inst['installment_id'])))
            self.table.setItem(row, 1, QTableWidgetItem(inst['name']))
            self.table.setItem(row, 2, QTableWidgetItem(str(inst['loan_id'])))
            self.table.setItem(row, 3, QTableWidgetItem(str(inst['installment_number'])))
            self.table.setItem(row, 4, QTableWidgetItem(str(inst['due_date'])))
            self.table.setItem(row, 5, QTableWidgetItem(f"Rs. {inst['amount']:,.2f}"))
            self.table.setItem(row, 6, QTableWidgetItem(inst['paid_status']))
            
            # Mark paid button
            pay_btn = QPushButton("Pay Now")
            pay_btn.setStyleSheet("""
                QPushButton {
                    background-color: #e74c3c;
                    color: white;
                    border: none;
                    border-radius: 3px;
                }
            """)
            pay_btn.clicked.connect(lambda checked, iid=inst['installment_id']: 
                                  self.mark_paid(iid))
            self.table.setCellWidget(row, 7, pay_btn)
    
    def populate_table(self, loans):
        """Populate table with installments"""
        self.table.setRowCount(0)
        
        for loan in loans:
            installments = self.db.get_loan_installments(loan['loan_id'])
            customer = self.db.get_customer(loan['customer_id'])
            
            for inst in installments:
                self.add_table_row(customer, inst, loan['loan_id'])
    
    def add_table_row(self, customer, installment, loan_id):
        """Add row to table"""
        row = self.table.rowCount()
        self.table.insertRow(row)
        
        self.table.setItem(row, 0, QTableWidgetItem(str(installment['installment_id'])))
        self.table.setItem(row, 1, QTableWidgetItem(customer['name']))
        self.table.setItem(row, 2, QTableWidgetItem(str(loan_id)))
        self.table.setItem(row, 3, QTableWidgetItem(str(installment['installment_number'])))
        self.table.setItem(row, 4, QTableWidgetItem(str(installment['due_date'])))
        self.table.setItem(row, 5, QTableWidgetItem(f"Rs. {installment['amount']:,.2f}"))
        self.table.setItem(row, 6, QTableWidgetItem(installment['paid_status']))
        
        if installment['paid_status'] == 'unpaid':
            pay_btn = QPushButton("Mark Paid")
            pay_btn.clicked.connect(lambda checked, iid=installment['installment_id']: 
                                  self.mark_paid(iid))
            self.table.setCellWidget(row, 7, pay_btn)
        else:
            status = QLabel("✓ Paid")
            status.setFont(QFont("Arial", 9))
            self.table.setCellWidget(row, 7, status)
    
    def mark_paid(self, installment_id):
        """Mark installment as paid"""
        today = datetime.now().strftime("%Y-%m-%d")
        
        if self.db.mark_installment_paid(installment_id, today, 0):
            QMessageBox.information(self, "Success", "Installment marked as paid!")
            self.load_installments()
        else:
            QMessageBox.warning(self, "Error", "Failed to mark installment as paid")
