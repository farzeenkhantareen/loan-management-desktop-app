"""
Login Window
"""

from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QLineEdit, QPushButton, QMessageBox)
from PyQt6.QtCore import Qt, QTimer
from PyQt6.QtGui import QPixmap, QFont, QColor
from database.db_manager import DatabaseManager
from ui.main_window import MainWindow
from config.settings import APP_NAME, APP_VERSION, WINDOW_WIDTH, WINDOW_HEIGHT


class LoginWindow(QWidget):
    """Login window for user authentication"""
    
    def __init__(self):
        super().__init__()
        self.db = DatabaseManager()
        self.main_window = None
        self.init_ui()
    
    def init_ui(self):
        """Initialize UI"""
        self.setWindowTitle(APP_NAME)
        self.setGeometry(100, 100, 500, 400)
        self.setStyleSheet(self.get_stylesheet())
        
        # Main layout
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(50, 50, 50, 50)
        main_layout.setSpacing(20)
        
        # Title
        title_label = QLabel("LOAN MANAGEMENT")
        title_label.setFont(QFont("Arial", 24, QFont.Weight.Bold))
        title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title_label.setStyleSheet("color: #2c3e50; margin-bottom: 5px;")
        main_layout.addWidget(title_label)
        
        subtitle_label = QLabel("SYSTEM")
        subtitle_label.setFont(QFont("Arial", 18, QFont.Weight.Bold))
        subtitle_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        subtitle_label.setStyleSheet("color: #3498db; letter-spacing: 2px;")
        main_layout.addWidget(subtitle_label)
        
        main_layout.addSpacing(30)
        
        # Username
        username_label = QLabel("Username:")
        username_label.setFont(QFont("Arial", 10))
        main_layout.addWidget(username_label)
        
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Enter username")
        self.username_input.setMinimumHeight(40)
        main_layout.addWidget(self.username_input)
        
        # Password
        password_label = QLabel("Password:")
        password_label.setFont(QFont("Arial", 10))
        main_layout.addWidget(password_label)
        
        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Enter password")
        self.password_input.setEchoMode(QLineEdit.EchoMode.Password)
        self.password_input.setMinimumHeight(40)
        main_layout.addWidget(self.password_input)
        
        # Info label
        self.info_label = QLabel("Default: admin / admin123")
        self.info_label.setFont(QFont("Arial", 9))
        self.info_label.setStyleSheet("color: #95a5a6;")
        main_layout.addWidget(self.info_label)
        
        main_layout.addSpacing(20)
        
        # Login button
        self.login_btn = QPushButton("LOGIN")
        self.login_btn.setMinimumHeight(45)
        self.login_btn.setFont(QFont("Arial", 11, QFont.Weight.Bold))
        self.login_btn.setStyleSheet("""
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
            QPushButton:pressed {
                background-color: #1f618d;
            }
        """)
        self.login_btn.clicked.connect(self.handle_login)
        main_layout.addWidget(self.login_btn)
        
        # Exit button
        exit_btn = QPushButton("EXIT")
        exit_btn.setMinimumHeight(40)
        exit_btn.setStyleSheet("""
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
        exit_btn.clicked.connect(self.close)
        main_layout.addWidget(exit_btn)
        
        main_layout.addStretch()
        
        # Version label
        version_label = QLabel(f"Version {APP_VERSION}")
        version_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        version_label.setStyleSheet("color: #bdc3c7; font-size: 9px;")
        main_layout.addWidget(version_label)
        
        self.setLayout(main_layout)
        
        # Connect enter key
        self.username_input.returnPressed.connect(self.handle_login)
        self.password_input.returnPressed.connect(self.handle_login)
        
        # Set focus
        self.username_input.setFocus()
    
    def handle_login(self):
        """Handle login action"""
        username = self.username_input.text().strip()
        password = self.password_input.text().strip()
        
        if not username or not password:
            QMessageBox.warning(self, "Validation Error", "Please enter username and password")
            return
        
        # Authenticate
        user = self.db.authenticate_user(username, password)
        
        if user:
            self.info_label.setText("✓ Login successful. Loading...")
            self.info_label.setStyleSheet("color: #27ae60;")
            
            # Open main window
            self.main_window = MainWindow(user)
            self.main_window.show()
            
            # Close login window
            QTimer.singleShot(500, self.close)
        else:
            self.info_label.setText("✗ Invalid username or password")
            self.info_label.setStyleSheet("color: #e74c3c;")
            self.password_input.clear()
            self.password_input.setFocus()
    
    def get_stylesheet(self):
        """Get window stylesheet"""
        return """
            QWidget {
                background-color: #f5f6fa;
            }
            QLineEdit {
                border: 2px solid #bdc3c7;
                border-radius: 5px;
                padding: 8px;
                font-size: 11px;
            }
            QLineEdit:focus {
                border: 2px solid #3498db;
                background-color: #ffffff;
            }
        """
