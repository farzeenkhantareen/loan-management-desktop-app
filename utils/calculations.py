"""
Financial Calculations Utilities
"""

from datetime import datetime, timedelta


def calculate_monthly_installment(remaining_balance, duration_months, interest_rate=0.14):
    """
    Calculate monthly installment amount
    
    Args:
        remaining_balance: Amount to be paid (total - advance)
        duration_months: Loan duration in months
        interest_rate: Interest rate as decimal (0.14 = 14%)
    
    Returns:
        Monthly installment amount
    """
    if duration_months <= 0:
        return 0
    
    # Apply interest
    with_interest = remaining_balance * (1 + interest_rate)
    monthly = with_interest / duration_months
    
    return round(monthly, 2)


def calculate_total_with_interest(amount, interest_rate):
    """Calculate total amount with interest"""
    return round(amount * (1 + interest_rate), 2)


def generate_installment_dates(start_date, num_installments):
    """
    Generate installment due dates
    
    Args:
        start_date: Start date string (YYYY-MM-DD)
        num_installments: Number of installments
    
    Returns:
        List of due dates
    """
    dates = []
    current = datetime.strptime(start_date, "%Y-%m-%d")
    
    for i in range(1, num_installments + 1):
        due_date = current + timedelta(days=30*i)
        dates.append(due_date.strftime("%Y-%m-%d"))
    
    return dates


def calculate_days_overdue(due_date_str):
    """Calculate days overdue"""
    due_date = datetime.strptime(due_date_str, "%Y-%m-%d").date()
    today = datetime.now().date()
    
    if today > due_date:
        return (today - due_date).days
    return 0


def is_overdue(due_date_str):
    """Check if payment is overdue"""
    due_date = datetime.strptime(due_date_str, "%Y-%m-%d").date()
    today = datetime.now().date()
    return today > due_date


def format_currency(amount, currency_symbol="Rs."):
    """Format amount as currency"""
    return f"{currency_symbol} {amount:,.2f}"
