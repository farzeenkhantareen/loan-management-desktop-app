"""
Common Dialogs
"""

from PyQt6.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit,
                             QTextEdit, QPushButton, QMessageBox)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont


class AddCustomerDialog(QDialog):
    """Dialog to add/edit customer"""
    
    def __init__(self, customer=None):
        super().__init__()
        self.customer = customer
        self.init_ui()
    
    def init_ui(self):
        """Initialize UI"""
        title = "Edit Customer" if self.customer else "Add New Customer"
        self.setWindowTitle(title)
        self.setGeometry(100, 100, 500, 600)
        
        layout = QVBoxLayout()
        layout.setSpacing(10)
        
        # Title
        title_label = QLabel(title)
        title_label.setFont(QFont("Arial", 14, QFont.Weight.Bold))
        layout.addWidget(title_label)
        
        # Form fields
        fields = [
            ("Name:", "name"),
            ("Father Name:", "father_name"),
            ("Phone:", "phone"),
            ("Email:", "email"),
            ("CNIC:", "cnic"),
            ("Address:", "address"),
        ]
        
        self.fields = {}
        
        for label_text, field_name in fields:
            label = QLabel(label_text)
            label.setFont(QFont("Arial", 10))
            layout.addWidget(label)
            
            if field_name == "address":
                field = QTextEdit()
                field.setMinimumHeight(80)
            else:
                field = QLineEdit()
            
            field.setMinimumHeight(35)
            
            if self.customer:
                field.setText(str(self.customer.get(field_name) or ""))
            
            self.fields[field_name] = field
            layout.addWidget(field)
        
        layout.addSpacing(20)
        
        # Buttons
        buttons_layout = QHBoxLayout()
        
        save_btn = QPushButton("Save")
        save_btn.setMinimumHeight(40)
        save_btn.setStyleSheet("""
            QPushButton {
                background-color: #27ae60;
                color: white;
                border: none;
                border-radius: 3px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #229954;
            }
        """)
        save_btn.clicked.connect(self.save)
        buttons_layout.addWidget(save_btn)
        
        cancel_btn = QPushButton("Cancel")
        cancel_btn.setMinimumHeight(40)
        cancel_btn.clicked.connect(self.reject)
        buttons_layout.addWidget(cancel_btn)
        
        layout.addLayout(buttons_layout)
        
        self.setLayout(layout)
    
    def save(self):
        """Save customer"""
        name = self.fields['name'].text().strip()
        phone = self.fields['phone'].text().strip()
        
        if not name or not phone:
            QMessageBox.warning(self, "Validation", "Name and Phone are required!")
            return
        
        self.accept()
    
    def get_data(self):
        """Get customer data"""
        return {
            'name': self.fields['name'].text().strip(),
            'father_name': self.fields['father_name'].text().strip(),
            'phone': self.fields['phone'].text().strip(),
            'email': self.fields['email'].text().strip(),
            'cnic': self.fields['cnic'].text().strip(),
            'address': self.fields['address'].toPlainText().strip(),
        }
