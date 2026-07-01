"""
Loan Management System
Main Entry Point
"""

import sys
import os
from PyQt6.QtWidgets import QApplication
from ui.login_window import LoginWindow
from database.db_manager import DatabaseManager

def main():
    """Initialize and run the application"""
    
    # Initialize database
    db = DatabaseManager()
    db.initialize_database()
    
    # Create Qt application
    app = QApplication(sys.argv)
    
    # Set application style
    app.setStyle('Fusion')
    
    # Create and show login window
    login_window = LoginWindow()
    login_window.show()
    
    # Run application
    sys.exit(app.exec())

if __name__ == '__main__':
    main()
