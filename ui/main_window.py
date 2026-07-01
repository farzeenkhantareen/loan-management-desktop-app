"""
Main Application Window
"""

from PyQt6.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
                             QPushButton, QLabel, QStackedWidget, QMessageBox)
from PyQt6.QtCore import Qt, QTimer
from PyQt6.QtGui import QFont, QIcon
from database.db_manager import DatabaseManager
from ui.dashboard import DashboardWidget
from ui.customer_management import CustomerManagementWidget
from ui.customer_profile import CustomerProfileWidget
from ui.loan_management import LoanManagementWidget
from ui.installment_management import InstallmentManagementWidget
from ui.search_window import SearchWidget
from ui.reports_window import ReportsWidget
from config.settings import APP_NAME, APP_VERSION, WINDOW_WIDTH, WINDOW_HEIGHT


class MainWindow(QMainWindow):
    """Main application window"""
    
    def __init__(self, user):
        super().__init__()
        self.user = user
        self.db = DatabaseManager()
        self.current_customer_id = None
        self.init_ui()
        self.start_notification_checker()
    
    def init_ui(self):
        """Initialize UI"""
        self.setWindowTitle(f"{APP_NAME} v{APP_VERSION} - {self.user['full_name']}")
        self.setGeometry(100, 100, WINDOW_WIDTH, WINDOW_HEIGHT)
        self.setMinimumSize(1000, 700)
        self.setStyleSheet(self.get_stylesheet())
        
        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Main layout
        main_layout = QHBoxLayout()
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        
        # Sidebar
        sidebar = self.create_sidebar()
        main_layout.addWidget(sidebar, 0)
        
        # Content area
        self.stacked_widget = QStackedWidget()
        self.dashboard_widget = DashboardWidget(self)
        self.customer_widget = CustomerManagementWidget(self)
        self.profile_widget = CustomerProfileWidget(self)
        self.loan_widget = LoanManagementWidget(self)
        self.installment_widget = InstallmentManagementWidget(self)
        self.search_widget = SearchWidget(self)
        self.reports_widget = ReportsWidget(self)
        
        self.stacked_widget.addWidget(self.dashboard_widget)
        self.stacked_widget.addWidget(self.customer_widget)
        self.stacked_widget.addWidget(self.profile_widget)
        self.stacked_widget.addWidget(self.loan_widget)
        self.stacked_widget.addWidget(self.installment_widget)
        self.stacked_widget.addWidget(self.search_widget)
        self.stacked_widget.addWidget(self.reports_widget)
        
        main_layout.addWidget(self.stacked_widget, 1)
        
        central_widget.setLayout(main_layout)
        
        # Show dashboard initially
        self.show_dashboard()
    
    def create_sidebar(self):
        """Create sidebar navigation"""
        sidebar = QWidget()
        sidebar.setStyleSheet("""
            QWidget {
                background-color: #2c3e50;
            }
        """)
        sidebar.setMaximumWidth(250)
        sidebar.setMinimumWidth(200)
        
        layout = QVBoxLayout()
        layout.setContentsMargins(0, 20, 0, 20)
        layout.setSpacing(10)
        
        # Logo/Title
        title_label = QLabel("LOAN SYSTEM")
        title_label.setFont(QFont("Arial", 14, QFont.Weight.Bold))
        title_label.setStyleSheet("color: #ecf0f1; padding-left: 15px;")
        layout.addWidget(title_label)
        
        subtitle_label = QLabel("Management System")
        subtitle_label.setFont(QFont("Arial", 9))
        subtitle_label.setStyleSheet("color: #95a5a6; padding-left: 15px;")
        layout.addWidget(subtitle_label)
        
        layout.addSpacing(20)
        
        # User info
        user_label = QLabel(f"User: {self.user['full_name']}")
        user_label.setFont(QFont("Arial", 9))
        user_label.setStyleSheet("color: #bdc3c7;")
        layout.addWidget(user_label)
        
        role_label = QLabel(f"Role: {self.user['role'].title()}")
        role_label.setFont(QFont("Arial", 9))
        role_label.setStyleSheet("color: #95a5a6;")
        layout.addWidget(role_label)
        
        layout.addSpacing(30)
        
        # Menu buttons
        buttons = [
            ("📊 Dashboard", self.show_dashboard),
            ("👥 Customers", self.show_customers),
            ("📋 Create Loan", self.show_loan_management),
            ("📅 Installments", self.show_installments),
            ("🔍 Search", self.show_search),
            ("📈 Reports", self.show_reports),
        ]
        
        for text, callback in buttons:
            btn = QPushButton(text)
            btn.setMinimumHeight(45)
            btn.setFont(QFont("Arial", 10))
            btn.setStyleSheet("""
                QPushButton {
                    background-color: #34495e;
                    color: #ecf0f1;
                    border: none;
                    border-radius: 5px;
                    text-align: left;
                    padding-left: 15px;
                }
                QPushButton:hover {
                    background-color: #3498db;
                }
                QPushButton:pressed {
                    background-color: #2980b9;
                }
            """)
            btn.clicked.connect(callback)
            layout.addWidget(btn)
        
        layout.addStretch()
        
        # Backup button
        backup_btn = QPushButton("💾 Backup Database")
        backup_btn.setMinimumHeight(40)
        backup_btn.setStyleSheet("""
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
        backup_btn.clicked.connect(self.backup_database)
        layout.addWidget(backup_btn)
        
        # Logout button
        logout_btn = QPushButton("🚪 Logout")
        logout_btn.setMinimumHeight(40)
        logout_btn.setStyleSheet("""
            QPushButton {
                background-color: #e74c3c;
                color: white;
                border: none;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #c0392b;
            }
        """)
        logout_btn.clicked.connect(self.logout)
        layout.addWidget(logout_btn)
        
        sidebar.setLayout(layout)
        return sidebar
    
    # Navigation methods
    def show_dashboard(self):
        """Show dashboard"""
        self.stacked_widget.setCurrentWidget(self.dashboard_widget)
        self.dashboard_widget.load_data()
    
    def show_customers(self):
        """Show customer management"""
        self.stacked_widget.setCurrentWidget(self.customer_widget)
        self.customer_widget.load_customers()
    
    def show_loan_management(self):
        """Show loan management"""
        self.stacked_widget.setCurrentWidget(self.loan_widget)
    
    def show_installments(self):
        """Show installments"""
        self.stacked_widget.setCurrentWidget(self.installment_widget)
        self.installment_widget.load_installments()
    
    def show_search(self):
        """Show search"""
        self.stacked_widget.setCurrentWidget(self.search_widget)
    
    def show_reports(self):
        """Show reports"""
        self.stacked_widget.setCurrentWidget(self.reports_widget)
        self.reports_widget.load_data()
    
    def show_customer_profile(self, customer_id):
        """Show customer profile"""
        self.current_customer_id = customer_id
        self.stacked_widget.setCurrentWidget(self.profile_widget)
        self.profile_widget.load_customer(customer_id)
    
    def start_notification_checker(self):
        """Start periodic notification checker"""
        self.timer = QTimer()
        self.timer.timeout.connect(self.check_notifications)
        self.timer.start(60000)  # Check every minute
    
    def check_notifications(self):
        """Check for due installments"""
        from datetime import datetime
        today = datetime.now().strftime("%Y-%m-%d")
        due_installments = self.db.get_due_installments(today)
        
        if due_installments:
            self.show_notification(len(due_installments), due_installments)
    
    def show_notification(self, count, installments):
        """Show notification for due payments"""
        message = f"{count} payment(s) due today:\n\n"
        for inst in installments[:3]:
            message += f"• {inst['name']}: Rs. {inst['amount']}\n"
        
        if count > 3:
            message += f"... and {count - 3} more"
        
        QMessageBox.information(self, "Payment Reminder", message)
    
    def backup_database(self):
        """Create database backup"""
        backup_path = self.db.backup_database()
        if backup_path:
            QMessageBox.information(self, "Success", f"Database backed up to:\n{backup_path}")
        else:
            QMessageBox.warning(self, "Error", "Failed to backup database")
    
    def logout(self):
        """Logout user"""
        reply = QMessageBox.question(self, "Confirm", "Are you sure you want to logout?",
                                     QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        if reply == QMessageBox.StandardButton.Yes:
            self.close()
            from ui.login_window import LoginWindow
            login = LoginWindow()
            login.show()
    
    def get_stylesheet(self):
        """Get application stylesheet"""
        return """
            QMainWindow {
                background-color: #ecf0f1;
            }
            QLabel {
                color: #2c3e50;
            }
            QTableWidget {
                background-color: white;
                gridline-color: #bdc3c7;
                color: #2c3e50;
            }
            QTableWidget::item {
                padding: 5px;
            }
            QHeaderView::section {
                background-color: #34495e;
                color: white;
                padding: 5px;
                border: none;
            }
            QLineEdit, QTextEdit, QComboBox {
                border: 1px solid #bdc3c7;
                border-radius: 3px;
                padding: 5px;
                background-color: white;
            }
            QLineEdit:focus {
                border: 2px solid #3498db;
            }
            QPushButton {
                background-color: #3498db;
                color: white;
                border: none;
                border-radius: 3px;
                padding: 5px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #2980b9;
            }
        """
