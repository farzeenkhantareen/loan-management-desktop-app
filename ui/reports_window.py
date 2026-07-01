"""
Reports Widget
"""

from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
                             QTableWidget, QTableWidgetItem, QMessageBox, QTabWidget)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont
from database.db_manager import DatabaseManager
from datetime import datetime


class ReportsWidget(QWidget):
    """Reports widget"""
    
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
        title_label = QLabel("Reports & Analytics")
        title_label.setFont(QFont("Arial", 20, QFont.Weight.Bold))
        layout.addWidget(title_label)
        
        # Tabs
        tabs = QTabWidget()
        
        # Active Loans Report
        active_loans_widget = self.create_active_loans_tab()
        tabs.addTab(active_loans_widget, "Active Loans")
        
        # Overdue Report
        overdue_widget = self.create_overdue_tab()
        tabs.addTab(overdue_widget, "Overdue Payments")
        
        # Statistics
        stats_widget = self.create_statistics_tab()
        tabs.addTab(stats_widget, "Statistics")
        
        layout.addWidget(tabs)
        
        # Export buttons
        export_layout = QHBoxLayout()
        export_layout.addStretch()
        
        export_btn = QPushButton("📊 Export to Excel")
        export_btn.setMinimumHeight(40)
        export_btn.clicked.connect(self.export_to_excel)
        export_layout.addWidget(export_btn)
        
        refresh_btn = QPushButton("🔄 Refresh")
        refresh_btn.setMinimumHeight(40)
        refresh_btn.clicked.connect(self.load_data)
        export_layout.addWidget(refresh_btn)
        
        layout.addLayout(export_layout)
        
        self.setLayout(layout)
    
    def create_active_loans_tab(self):
        """Create active loans report tab"""
        widget = QWidget()
        layout = QVBoxLayout()
        
        self.active_loans_table = QTableWidget()
        self.active_loans_table.setColumnCount(7)
        self.active_loans_table.setHorizontalHeaderLabels([
            "Loan ID", "Customer", "Phone", "Product", "Total Price", 
            "Remaining", "Duration"
        ])
        self.active_loans_table.setMinimumHeight(500)
        layout.addWidget(self.active_loans_table)
        
        widget.setLayout(layout)
        return widget
    
    def create_overdue_tab(self):
        """Create overdue report tab"""
        widget = QWidget()
        layout = QVBoxLayout()
        
        self.overdue_table = QTableWidget()
        self.overdue_table.setColumnCount(7)
        self.overdue_table.setHorizontalHeaderLabels([
            "Installment ID", "Customer", "Phone", "Product", "Due Date",
            "Amount", "Days Overdue"
        ])
        self.overdue_table.setMinimumHeight(500)
        layout.addWidget(self.overdue_table)
        
        widget.setLayout(layout)
        return widget
    
    def create_statistics_tab(self):
        """Create statistics tab"""
        widget = QWidget()
        layout = QVBoxLayout()
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(20)
        
        # Info labels
        self.total_customers_label = QLabel()
        self.total_customers_label.setFont(QFont("Arial", 12))
        layout.addWidget(self.total_customers_label)
        
        self.active_loans_label = QLabel()
        self.active_loans_label.setFont(QFont("Arial", 12))
        layout.addWidget(self.active_loans_label)
        
        self.total_revenue_label = QLabel()
        self.total_revenue_label.setFont(QFont("Arial", 12))
        layout.addWidget(self.total_revenue_label)
        
        self.overdue_label = QLabel()
        self.overdue_label.setFont(QFont("Arial", 12, QFont.Weight.Bold))
        self.overdue_label.setStyleSheet("color: #e74c3c;")
        layout.addWidget(self.overdue_label)
        
        self.due_today_label = QLabel()
        self.due_today_label.setFont(QFont("Arial", 12, QFont.Weight.Bold))
        self.due_today_label.setStyleSheet("color: #f39c12;")
        layout.addWidget(self.due_today_label)
        
        layout.addStretch()
        
        widget.setLayout(layout)
        return widget
    
    def load_data(self):
        """Load all report data"""
        self.load_active_loans()
        self.load_overdue()
        self.load_statistics()
    
    def load_active_loans(self):
        """Load active loans report"""
        loans = self.db.get_active_loans_report()
        self.active_loans_table.setRowCount(0)
        
        for loan in loans:
            row = self.active_loans_table.rowCount()
            self.active_loans_table.insertRow(row)
            
            self.active_loans_table.setItem(row, 0, QTableWidgetItem(str(loan['loan_id'])))
            self.active_loans_table.setItem(row, 1, QTableWidgetItem(loan['name']))
            self.active_loans_table.setItem(row, 2, QTableWidgetItem(loan['phone']))
            self.active_loans_table.setItem(row, 3, QTableWidgetItem(loan['product_name']))
            self.active_loans_table.setItem(row, 4, QTableWidgetItem(f"Rs. {loan['total_price']:,.2f}"))
            self.active_loans_table.setItem(row, 5, QTableWidgetItem(f"Rs. {loan['remaining_balance']:,.2f}"))
            self.active_loans_table.setItem(row, 6, QTableWidgetItem(str(loan['duration_months'])))
    
    def load_overdue(self):
        """Load overdue report"""
        overdue = self.db.get_overdue_installments()
        self.overdue_table.setRowCount(0)
        
        today = datetime.now().date()
        
        for inst in overdue:
            row = self.overdue_table.rowCount()
            self.overdue_table.insertRow(row)
            
            due_date = datetime.strptime(inst['due_date'], "%Y-%m-%d").date()
            days_overdue = (today - due_date).days
            
            self.overdue_table.setItem(row, 0, QTableWidgetItem(str(inst['installment_id'])))
            self.overdue_table.setItem(row, 1, QTableWidgetItem(inst['name']))
            self.overdue_table.setItem(row, 2, QTableWidgetItem(inst['phone']))
            self.overdue_table.setItem(row, 3, QTableWidgetItem(inst['product_name']))
            self.overdue_table.setItem(row, 4, QTableWidgetItem(inst['due_date']))
            self.overdue_table.setItem(row, 5, QTableWidgetItem(f"Rs. {inst['amount']:,.2f}"))
            self.overdue_table.setItem(row, 6, QTableWidgetItem(f"{days_overdue} days"))
    
    def load_statistics(self):
        """Load statistics"""
        stats = self.db.get_dashboard_stats()
        
        self.total_customers_label.setText(
            f"Total Customers: {stats.get('total_customers', 0)}"
        )
        self.active_loans_label.setText(
            f"Active Loans: {stats.get('active_loans', 0)}"
        )
        self.total_revenue_label.setText(
            f"Total Revenue: Rs. {stats.get('total_revenue', 0):,.2f}"
        )
        self.overdue_label.setText(
            f"⚠️ Overdue Payments: {stats.get('overdue', 0)}"
        )
        self.due_today_label.setText(
            f"📌 Due Today: {stats.get('due_today', 0)}"
        )
    
    def export_to_excel(self):
        """Export reports to Excel"""
        try:
            from openpyxl import Workbook
            from openpyxl.styles import Font, PatternFill, Alignment
            
            wb = Workbook()
            ws = wb.active
            ws.title = "Active Loans"
            
            # Headers
            headers = ["Loan ID", "Customer", "Phone", "Product", "Total Price", "Remaining", "Duration"]
            for col, header in enumerate(headers, 1):
                cell = ws.cell(row=1, column=col, value=header)
                cell.font = Font(bold=True)
                cell.fill = PatternFill(start_color="3498db", end_color="3498db", fill_type="solid")
                cell.font = Font(bold=True, color="FFFFFF")
            
            # Data
            loans = self.db.get_active_loans_report()
            for row_idx, loan in enumerate(loans, 2):
                ws.cell(row=row_idx, column=1, value=loan['loan_id'])
                ws.cell(row=row_idx, column=2, value=loan['name'])
                ws.cell(row=row_idx, column=3, value=loan['phone'])
                ws.cell(row=row_idx, column=4, value=loan['product_name'])
                ws.cell(row=row_idx, column=5, value=loan['total_price'])
                ws.cell(row=row_idx, column=6, value=loan['remaining_balance'])
                ws.cell(row=row_idx, column=7, value=loan['duration_months'])
            
            # Save
            filename = f"loan_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
            wb.save(filename)
            
            QMessageBox.information(self, "Success", f"Report exported to {filename}")
        except ImportError:
            QMessageBox.warning(self, "Error", "openpyxl is not installed.\nPlease install it using: pip install openpyxl")
        except Exception as e:
            QMessageBox.warning(self, "Error", f"Failed to export: {str(e)}")
