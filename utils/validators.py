"""
Input Validators
"""

import re


def validate_phone(phone):
    """Validate phone number"""
    phone = phone.strip()
    # Pakistani phone format: 03XX-XXXXXXX or 03XXXXXXXXX
    pattern = r'^03\d{2}-?\d{7}$'
    return bool(re.match(pattern, phone))


def validate_cnic(cnic):
    """Validate CNIC number"""
    cnic = cnic.strip()
    # CNIC format: XXXXX-XXXXXXX-X
    pattern = r'^\d{5}-\d{7}-\d$'
    return bool(re.match(pattern, cnic))


def validate_email(email):
    """Validate email address"""
    email = email.strip()
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))


def validate_name(name):
    """Validate name"""
    return len(name.strip()) >= 2


def validate_amount(amount):
    """Validate amount"""
    try:
        return float(amount) > 0
    except ValueError:
        return False


def validate_loan_data(customer_id, product_name, total_price, duration):
    """Validate loan creation data"""
    if not customer_id:
        return False, "Customer is required"
    
    if not product_name or len(product_name) < 2:
        return False, "Product name is required"
    
    try:
        total = float(total_price)
        if total <= 0:
            return False, "Total price must be greater than 0"
    except ValueError:
        return False, "Invalid total price"
    
    try:
        dur = int(duration)
        if dur < 1 or dur > 36:
            return False, "Duration must be between 1 and 36 months"
    except ValueError:
        return False, "Invalid duration"
    
    return True, "Valid"
