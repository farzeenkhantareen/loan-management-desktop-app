"""
Customer Management Widget
"""

from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit,
                             QPushButton, QTableWidget, QTableWidgetItem, QDialog,
                             QMessageBox, QFileDialog)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont
from database.db_manager import DatabaseManager
from ui.dialogs import AddCustomerDialog


class CustomerManagementWidget(QWidget):
    """Customer management widget"""
    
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
        title_label = QLabel("Customer Management")
        title_label.setFont(QFont("Arial", 20, QFont.Weight.Bold))
        title_label.setStyleSheet("color: #2c3e50;")
        layout.addWidget(title_label)
        
        # Buttons layout
        buttons_layout = QHBoxLayout()
        buttons_layout.setSpacing(10)
        
        add_btn = QPushButton("➕ Add New Customer")
        add_btn.setMinimumHeight(40)
        add_btn.setStyleSheet("""
            QPushButton {
                background-color: #27ae60;
                color: white;
                border: none;
                border-radius: 5px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #229954;
            }
        """)
        add_btn.clicked.connect(self.add_customer)
        buttons_layout.addWidget(add_btn)
        
        refresh_btn = QPushButton("🔄 Refresh")
        refresh_btn.setMinimumHeight(40)
        refresh_btn.clicked.connect(self.load_customers)
        buttons_layout.addWidget(refresh_btn)
        
        buttons_layout.addStretch()
        
        layout.addLayout(buttons_layout)
        
        # Search
        search_layout = QHBoxLayout()
        search_label = QLabel("Search:")
        search_label.setFont(QFont("Arial", 10))
        search_layout.addWidget(search_label)
        
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Search by name, phone, or CNIC...")
        self.search_input.setMinimumHeight(35)
        self.search_input.textChanged.connect(self.search_customers)
        search_layout.addWidget(self.search_input)
        
        layout.addLayout(search_layout)
        
        # Table
        self.table = QTableWidget()
        self.table.setColumnCount(7)
        self.table.setHorizontalHeaderLabels([
            "ID", "Name", "Phone", "CNIC", "Address", "Email", "Actions"
        ])
        self.table.setMinimumHeight(400)
        self.table.setStyleSheet("""
            QTableWidget {
                background-color: white;
                border: 1px solid #bdc3c7;
            }
            QTableWidget::item {
                padding: 8px;
            }
        """)
        layout.addWidget(self.table)
        
        self.setLayout(layout)
    
    def load_customers(self):
        """Load customers from database"""
        customers = self.db.get_all_customers()
        self.populate_table(customers)
    
    def search_customers(self):
        """Search customers"""
        search_term = self.search_input.text().strip()
        if search_term:
            customers = self.db.search_customers(search_term)
        else:
            customers = self.db.get_all_customers()
        self.populate_table(customers)
    
    def populate_table(self, customers):
        """Populate table with customers"""
        self.table.setRowCount(0)
        
        for customer in customers:
            row_position = self.table.rowCount()
            self.table.insertRow(row_position)
            
            self.table.setItem(row_position, 0, QTableWidgetItem(str(customer['customer_id'])))
            self.table.setItem(row_position, 1, QTableWidgetItem(customer['name']))
            self.table.setItem(row_position, 2, QTableWidgetItem(customer['phone']))
            self.table.setItem(row_position, 3, QTableWidgetItem(customer['cnic'] or ""))
            self.table.setItem(row_position, 4, QTableWidgetItem(customer['address'] or ""))
            self.table.setItem(row_position, 5, QTableWidgetItem(customer['email'] or ""))
            
            # Actions
            actions_widget = QWidget()
            actions_layout = QHBoxLayout()
            actions_layout.setContentsMargins(0, 0, 0, 0)
            
            view_btn = QPushButton("👁️")
            view_btn.setMaximumWidth(40)
            view_btn.clicked.connect(lambda checked, cid=customer['customer_id']: 
                                   self.main_window.show_customer_profile(cid))
            actions_layout.addWidget(view_btn)
            
            edit_btn = QPushButton("✏️")
            edit_btn.setMaximumWidth(40)
            edit_btn.clicked.connect(lambda checked, cid=customer['customer_id']: 
                                    self.edit_customer(cid))
            actions_layout.addWidget(edit_btn)
            
            actions_widget.setLayout(actions_layout)
            self.table.setCellWidget(row_position, 6, actions_widget)
    
    def add_customer(self):
        """Add new customer"""
        dialog = AddCustomerDialog()
        if dialog.exec() == QDialog.DialogCode.Accepted:
            customer_data = dialog.get_data()
            customer_id = self.db.add_customer(**customer_data)
            
            if customer_id:
                QMessageBox.information(self, "Success", 
                                       f"Customer added successfully!\nID: {customer_id}")
                self.load_customers()
            else:
                QMessageBox.warning(self, "Error", "Failed to add customer.\nPhone or CNIC might be duplicate.")
    
    def edit_customer(self, customer_id):
        """Edit customer"""
        customer = self.db.get_customer(customer_id)
        dialog = AddCustomerDialog(customer)
        
        if dialog.exec() == QDialog.DialogCode.Accepted:
            customer_data = dialog.get_data()
            if self.db.update_customer(customer_id, **customer_data):
                QMessageBox.information(self, "Success", "Customer updated successfully!")
                self.load_customers()
            else:
                QMessageBox.warning(self, "Error", "Failed to update customer.")
