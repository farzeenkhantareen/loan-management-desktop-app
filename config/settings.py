"""
Application Configuration and Settings
"""

import os
from pathlib import Path

# Application Info
APP_NAME = "Loan Management System"
APP_VERSION = "1.0.0"
APP_AUTHOR = "Loan Management System"

# Paths
BASE_DIR = Path(__file__).parent.parent
DATABASE_PATH = os.path.join(BASE_DIR, 'database', 'loan_system.db')
RESOURCES_PATH = os.path.join(BASE_DIR, 'resources')

# Database
DB_NAME = 'loan_system.db'
DB_LOCATION = DATABASE_PATH

# UI Settings
WINDOW_WIDTH = 1200
WINDOW_HEIGHT = 800
WINDOW_MIN_WIDTH = 1000
WINDOW_MIN_HEIGHT = 700

# Date Format
DATE_FORMAT = "%Y-%m-%d"
DISPLAY_DATE_FORMAT = "%d-%m-%Y"

# Currency Settings
CURRENCY_SYMBOL = "Rs."
DECIMAL_PLACES = 2

# Default Login Credentials (change these in production!)
DEFAULT_USERS = {
    'admin': {
        'password': 'admin123',
        'role': 'admin',
        'full_name': 'System Administrator'
    },
    'employee': {
        'password': 'emp123',
        'role': 'employee',
        'full_name': 'Staff Member'
    }
}

# Loan Settings
DEFAULT_INTEREST_RATE = 0.14  # 14%
MAX_LOAN_DURATION = 36  # months
MIN_LOAN_DURATION = 3  # months

# Notification Settings
CHECK_NOTIFICATIONS_ON_STARTUP = True
NOTIFICATION_SOUND_ENABLED = True

# Report Settings
EXPORT_FORMAT_EXCEL = 'xlsx'
EXPORT_FORMAT_PDF = 'pdf'

# File Upload Settings
MAX_IMAGE_SIZE = 5 * 1024 * 1024  # 5MB
ALLOWED_IMAGE_FORMATS = ['jpg', 'jpeg', 'png', 'bmp']

# Pagination
ITEMS_PER_PAGE = 20

# Backup Settings
AUTO_BACKUP_ENABLED = True
BACKUP_DIRECTORY = os.path.join(BASE_DIR, 'backups')

# Create necessary directories
os.makedirs(RESOURCES_PATH, exist_ok=True)
os.makedirs(os.path.dirname(DATABASE_PATH), exist_ok=True)
os.makedirs(BACKUP_DIRECTORY, exist_ok=True)
