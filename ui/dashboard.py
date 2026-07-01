"""
Dashboard Widget
"""

from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QPushButton, QGridLayout, QFrame)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont
from database.db_manager import DatabaseManager


class StatisticCard(QFrame):
    """Statistic card widget"""
    
    def __init__(self, title, value, color="#3498db"):
        super().__init__()
        self.setStyleSheet(f"""
            QFrame {{
                background-color: white;
                border: 2px solid {color};
                border-radius: 10px;
                padding: 20px;
            }}
        """)
        
        layout = QVBoxLayout()
        layout.setSpacing(10)
        
        title_label = QLabel(title)
        title_label.setFont(QFont("Arial", 10))
        title_label.setStyleSheet("color: #7f8c8d;")
        layout.addWidget(title_label)
        
        value_label = QLabel(str(value))
        value_label.setFont(QFont("Arial", 28, QFont.Weight.Bold))
        value_label.setStyleSheet(f"color: {color};")
        layout.addWidget(value_label)
        
        self.setLayout(layout)
        self.setMinimumHeight(150)


class DashboardWidget(QWidget):
    """Dashboard widget"""
    
    def __init__(self, main_window):
        super().__init__()
        self.main_window = main_window
        self.db = DatabaseManager()
        self.init_ui()
    
    def init_ui(self):
        """Initialize UI"""
        layout = QVBoxLayout()
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(20)
        
        # Title
        title_label = QLabel("Dashboard")
        title_label.setFont(QFont("Arial", 24, QFont.Weight.Bold))
        title_label.setStyleSheet("color: #2c3e50;")
        layout.addWidget(title_label)
        
        # Statistics section
        stats_layout = QGridLayout()
        stats_layout.setSpacing(15)
        
        self.total_customers_card = StatisticCard("Total Customers", 0, "#3498db")
        self.active_loans_card = StatisticCard("Active Loans", 0, "#2ecc71")
        self.due_today_card = StatisticCard("Due Today", 0, "#f39c12")
        self.overdue_card = StatisticCard("Overdue Payments", 0, "#e74c3c")
        
        stats_layout.addWidget(self.total_customers_card, 0, 0)
        stats_layout.addWidget(self.active_loans_card, 0, 1)
        stats_layout.addWidget(self.due_today_card, 0, 2)
        stats_layout.addWidget(self.overdue_card, 0, 3)
        
        layout.addLayout(stats_layout)
        
        # Quick actions
        layout.addSpacing(20)
        
        actions_label = QLabel("Quick Actions")
        actions_label.setFont(QFont("Arial", 14, QFont.Weight.Bold))
        layout.addWidget(actions_label)
        
        actions_layout = QHBoxLayout()
        actions_layout.setSpacing(10)
        
        buttons = [
            ("➕ Add Customer", self.main_window.show_customers),
            ("📋 Create Loan", self.main_window.show_loan_management),
            ("📅 View Installments", self.main_window.show_installments),
            ("🔍 Search Customer", self.main_window.show_search),
        ]
        
        for text, callback in buttons:
            btn = QPushButton(text)
            btn.setMinimumHeight(50)
            btn.setFont(QFont("Arial", 11))
            btn.setStyleSheet("""
                QPushButton {
                    background-color: #3498db;
                    color: white;
                    border: none;
                    border-radius: 5px;
                    font-weight: bold;
                }
                QPushButton:hover {
                    background-color: #2980b9;
                }
            """)
            btn.clicked.connect(callback)
            actions_layout.addWidget(btn)
        
        layout.addLayout(actions_layout)
        
        # Recent activity
        layout.addSpacing(20)
        activity_label = QLabel("System Information")
        activity_label.setFont(QFont("Arial", 14, QFont.Weight.Bold))
        layout.addWidget(activity_label)
        
        info_frame = QFrame()
        info_frame.setStyleSheet("""
            QFrame {
                background-color: white;
                border: 1px solid #bdc3c7;
                border-radius: 5px;
                padding: 15px;
            }
        """)
        
        info_layout = QVBoxLayout()
        
        self.info_label = QLabel()
        self.info_label.setFont(QFont("Arial", 10))
        self.info_label.setStyleSheet("color: #2c3e50;")
        self.info_label.setWordWrap(True)
        info_layout.addWidget(self.info_label)
        
        info_frame.setLayout(info_layout)
        layout.addWidget(info_frame)
        
        layout.addStretch()
        
        self.setLayout(layout)
    
    def load_data(self):
        """Load dashboard data"""
        stats = self.db.get_dashboard_stats()
        
        self.total_customers_card.findChild(QLabel).setText(str(stats.get('total_customers', 0)))
        self.active_loans_card.findChild(QLabel).setText(str(stats.get('active_loans', 0)))
        self.due_today_card.findChild(QLabel).setText(str(stats.get('due_today', 0)))
        self.overdue_card.findChild(QLabel).setText(str(stats.get('overdue', 0)))
        
        # Update info
        info_text = f"""
✓ System is running normally
✓ Total Revenue: Rs. {stats.get('total_revenue', 0):,.2f}
✓ Active Loans: {stats.get('active_loans', 0)}
✓ Customers: {stats.get('total_customers', 0)}
✓ Due Today: {stats.get('due_today', 0)}
✓ Overdue: {stats.get('overdue', 0)}

👉 Use the Quick Actions buttons above to manage customers and loans.
        """
        self.info_label.setText(info_text)
