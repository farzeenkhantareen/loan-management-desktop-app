"""
Search Widget
"""

from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit,
                             QPushButton, QTableWidget, QTableWidgetItem)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont
from database.db_manager import DatabaseManager


class SearchWidget(QWidget):
    """Search widget"""
    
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
        title_label = QLabel("Search Customers")
        title_label.setFont(QFont("Arial", 20, QFont.Weight.Bold))
        layout.addWidget(title_label)
        
        # Search input
        search_layout = QHBoxLayout()
        search_label = QLabel("Search by name, phone, or CNIC:")
        search_label.setFont(QFont("Arial", 11))
        search_layout.addWidget(search_label)
        
        self.search_input = QLineEdit()
        self.search_input.setMinimumHeight(40)
        self.search_input.setPlaceholderText("Enter search term...")
        self.search_input.returnPressed.connect(self.search)
        search_layout.addWidget(self.search_input)
        
        search_btn = QPushButton("🔍 Search")
        search_btn.setMinimumHeight(40)
        search_btn.setMinimumWidth(100)
        search_btn.clicked.connect(self.search)
        search_layout.addWidget(search_btn)
        
        layout.addLayout(search_layout)
        
        # Results table
        results_label = QLabel("Search Results")
        results_label.setFont(QFont("Arial", 12, QFont.Weight.Bold))
        layout.addWidget(results_label)
        
        self.results_table = QTableWidget()
        self.results_table.setColumnCount(7)
        self.results_table.setHorizontalHeaderLabels([
            "ID", "Name", "Phone", "CNIC", "Address", "Email", "Action"
        ])
        self.results_table.setMinimumHeight(400)
        layout.addWidget(self.results_table)
        
        layout.addStretch()
        
        self.setLayout(layout)
    
    def search(self):
        """Perform search"""
        search_term = self.search_input.text().strip()
        
        if not search_term:
            self.results_table.setRowCount(0)
            return
        
        customers = self.db.search_customers(search_term)
        self.populate_results(customers)
    
    def populate_results(self, customers):
        """Populate results table"""
        self.results_table.setRowCount(0)
        
        for customer in customers:
            row = self.results_table.rowCount()
            self.results_table.insertRow(row)
            
            self.results_table.setItem(row, 0, QTableWidgetItem(str(customer['customer_id'])))
            self.results_table.setItem(row, 1, QTableWidgetItem(customer['name']))
            self.results_table.setItem(row, 2, QTableWidgetItem(customer['phone']))
            self.results_table.setItem(row, 3, QTableWidgetItem(customer['cnic'] or ""))
            self.results_table.setItem(row, 4, QTableWidgetItem(customer['address'] or ""))
            self.results_table.setItem(row, 5, QTableWidgetItem(customer['email'] or ""))
            
            view_btn = QPushButton("View Profile")
            view_btn.clicked.connect(lambda checked, cid=customer['customer_id']: 
                                   self.main_window.show_customer_profile(cid))
            self.results_table.setCellWidget(row, 6, view_btn)
