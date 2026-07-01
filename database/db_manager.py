"""
Database Manager
Handles all database operations
"""

import sqlite3
import json
from datetime import datetime
from contextlib import contextmanager
from config.settings import DATABASE_PATH, DEFAULT_USERS
from database.db_models import ALL_TABLES


class DatabaseManager:
    """Manages all database operations"""
    
    def __init__(self, db_path=DATABASE_PATH):
        self.db_path = db_path
        self.connection = None
    
    @contextmanager
    def get_connection(self):
        """Context manager for database connection"""
        try:
            conn = sqlite3.connect(self.db_path)
            conn.row_factory = sqlite3.Row
            yield conn
            conn.commit()
        except sqlite3.Error as e:
            print(f"Database error: {e}")
            raise
        finally:
            if conn:
                conn.close()
    
    def initialize_database(self):
        """Initialize database with all tables"""
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                
                # Create all tables
                for table_schema in ALL_TABLES:
                    cursor.execute(table_schema)
                
                # Insert default users if they don't exist
                self._insert_default_users(cursor)
                
                conn.commit()
                print("✓ Database initialized successfully")
        except Exception as e:
            print(f"✗ Error initializing database: {e}")
            raise
    
    def _insert_default_users(self, cursor):
        """Insert default users into database"""
        try:
            cursor.execute("SELECT COUNT(*) FROM users")
            if cursor.fetchone()[0] == 0:
                for username, user_data in DEFAULT_USERS.items():
                    cursor.execute(
                        """INSERT INTO users (username, password, role, full_name)
                           VALUES (?, ?, ?, ?)""",
                        (username, user_data['password'], user_data['role'], user_data['full_name'])
                    )
        except sqlite3.Error as e:
            print(f"Error inserting default users: {e}")
    
    # ========================
    # USER OPERATIONS
    # ========================
    
    def authenticate_user(self, username, password):
        """Authenticate user login"""
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(
                    "SELECT * FROM users WHERE username = ? AND password = ?",
                    (username, password)
                )
                user = cursor.fetchone()
                return dict(user) if user else None
        except Exception as e:
            print(f"Authentication error: {e}")
            return None
    
    # ========================
    # CUSTOMER OPERATIONS
    # ========================
    
    def add_customer(self, name, father_name, phone, email, cnic, address, photo_path=None, cnic_image_path=None):
        """Add new customer"""
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(
                    """INSERT INTO customers 
                       (name, father_name, phone, email, cnic, address, photo_path, cnic_image_path)
                       VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
                    (name, father_name, phone, email, cnic, address, photo_path, cnic_image_path)
                )
                conn.commit()
                return cursor.lastrowid
        except sqlite3.IntegrityError as e:
            print(f"Customer add error (duplicate): {e}")
            return None
        except Exception as e:
            print(f"Customer add error: {e}")
            return None
    
    def get_customer(self, customer_id):
        """Get customer by ID"""
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute("SELECT * FROM customers WHERE customer_id = ?", (customer_id,))
                customer = cursor.fetchone()
                return dict(customer) if customer else None
        except Exception as e:
            print(f"Get customer error: {e}")
            return None
    
    def get_all_customers(self):
        """Get all customers"""
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute("SELECT * FROM customers ORDER BY created_at DESC")
                customers = cursor.fetchall()
                return [dict(customer) for customer in customers]
        except Exception as e:
            print(f"Get all customers error: {e}")
            return []
    
    def search_customers(self, search_term):
        """Search customers by name, phone, or CNIC"""
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                search_pattern = f"%{search_term}%"
                cursor.execute(
                    """SELECT * FROM customers 
                       WHERE name LIKE ? OR phone LIKE ? OR cnic LIKE ?
                       ORDER BY created_at DESC""",
                    (search_pattern, search_pattern, search_pattern)
                )
                customers = cursor.fetchall()
                return [dict(customer) for customer in customers]
        except Exception as e:
            print(f"Search customers error: {e}")
            return []
    
    def update_customer(self, customer_id, **kwargs):
        """Update customer information"""
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                fields = ', '.join([f"{key} = ?" for key in kwargs.keys()])
                values = list(kwargs.values()) + [customer_id]
                cursor.execute(
                    f"UPDATE customers SET {fields}, updated_at = CURRENT_TIMESTAMP WHERE customer_id = ?",
                    values
                )
                conn.commit()
                return True
        except Exception as e:
            print(f"Update customer error: {e}")
            return False
    
    # ========================
    # PRODUCT OPERATIONS
    # ========================
    
    def add_product(self, product_name, company, model, color, price):
        """Add new product"""
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(
                    """INSERT INTO products (product_name, company, model, color, price)
                       VALUES (?, ?, ?, ?, ?)""",
                    (product_name, company, model, color, price)
                )
                conn.commit()
                return cursor.lastrowid
        except Exception as e:
            print(f"Product add error: {e}")
            return None
    
    def get_all_products(self):
        """Get all products"""
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute("SELECT * FROM products ORDER BY created_at DESC")
                products = cursor.fetchall()
                return [dict(product) for product in products]
        except Exception as e:
            print(f"Get products error: {e}")
            return []
    
    # ========================
    # LOAN OPERATIONS
    # ========================
    
    def create_loan(self, customer_id, product_name, company, color, total_price,
                   advance_payment, remaining_balance, monthly_installment,
                   duration_months, interest_rate, start_date):
        """Create new loan"""
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(
                    """INSERT INTO loans 
                       (customer_id, product_name, company, color, total_price,
                        advance_payment, remaining_balance, monthly_installment,
                        duration_months, interest_rate, start_date)
                       VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                    (customer_id, product_name, company, color, total_price,
                     advance_payment, remaining_balance, monthly_installment,
                     duration_months, interest_rate, start_date)
                )
                conn.commit()
                return cursor.lastrowid
        except Exception as e:
            print(f"Loan creation error: {e}")
            return None
    
    def get_loan(self, loan_id):
        """Get loan details"""
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute("SELECT * FROM loans WHERE loan_id = ?", (loan_id,))
                loan = cursor.fetchone()
                return dict(loan) if loan else None
        except Exception as e:
            print(f"Get loan error: {e}")
            return None
    
    def get_customer_loans(self, customer_id):
        """Get all loans for a customer"""
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(
                    "SELECT * FROM loans WHERE customer_id = ? ORDER BY created_at DESC",
                    (customer_id,)
                )
                loans = cursor.fetchall()
                return [dict(loan) for loan in loans]
        except Exception as e:
            print(f"Get customer loans error: {e}")
            return []
    
    def get_all_loans(self):
        """Get all loans"""
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute("SELECT * FROM loans ORDER BY created_at DESC")
                loans = cursor.fetchall()
                return [dict(loan) for loan in loans]
        except Exception as e:
            print(f"Get all loans error: {e}")
            return []
    
    # ========================
    # INSTALLMENT OPERATIONS
    # ========================
    
    def add_installment(self, loan_id, installment_number, due_date, amount, remaining_balance):
        """Add installment"""
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(
                    """INSERT INTO installments 
                       (loan_id, installment_number, due_date, amount, remaining_balance)
                       VALUES (?, ?, ?, ?, ?)""",
                    (loan_id, installment_number, due_date, amount, remaining_balance)
                )
                conn.commit()
                return cursor.lastrowid
        except Exception as e:
            print(f"Add installment error: {e}")
            return None
    
    def get_loan_installments(self, loan_id):
        """Get all installments for a loan"""
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(
                    """SELECT * FROM installments WHERE loan_id = ? 
                       ORDER BY installment_number ASC""",
                    (loan_id,)
                )
                installments = cursor.fetchall()
                return [dict(inst) for inst in installments]
        except Exception as e:
            print(f"Get installments error: {e}")
            return []
    
    def mark_installment_paid(self, installment_id, paid_date, amount_paid):
        """Mark installment as paid"""
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(
                    """UPDATE installments 
                       SET paid_status = 'paid', paid_date = ?
                       WHERE installment_id = ?""",
                    (paid_date, installment_id)
                )
                
                # Add payment record
                cursor.execute(
                    """INSERT INTO payments (installment_id, payment_date, amount_paid)
                       VALUES (?, ?, ?)""",
                    (installment_id, paid_date, amount_paid)
                )
                
                conn.commit()
                return True
        except Exception as e:
            print(f"Mark paid error: {e}")
            return False
    
    def get_due_installments(self, due_date):
        """Get installments due on a specific date"""
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(
                    """SELECT i.*, l.customer_id, c.name, c.phone, l.product_name
                       FROM installments i
                       JOIN loans l ON i.loan_id = l.loan_id
                       JOIN customers c ON l.customer_id = c.customer_id
                       WHERE DATE(i.due_date) = ? AND i.paid_status = 'unpaid'
                       ORDER BY c.name""",
                    (due_date,)
                )
                installments = cursor.fetchall()
                return [dict(inst) for inst in installments]
        except Exception as e:
            print(f"Get due installments error: {e}")
            return []
    
    def get_overdue_installments(self):
        """Get overdue unpaid installments"""
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(
                    """SELECT i.*, l.customer_id, c.name, c.phone, l.product_name
                       FROM installments i
                       JOIN loans l ON i.loan_id = l.loan_id
                       JOIN customers c ON l.customer_id = c.customer_id
                       WHERE DATE(i.due_date) < DATE('now') AND i.paid_status = 'unpaid'
                       ORDER BY i.due_date ASC"""
                )
                installments = cursor.fetchall()
                return [dict(inst) for inst in installments]
        except Exception as e:
            print(f"Get overdue installments error: {e}")
            return []
    
    # ========================
    # STATISTICS
    # ========================
    
    def get_dashboard_stats(self):
        """Get dashboard statistics"""
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                
                # Total customers
                cursor.execute("SELECT COUNT(*) as count FROM customers")
                total_customers = cursor.fetchone()['count']
                
                # Active loans
                cursor.execute("SELECT COUNT(*) as count FROM loans WHERE status = 'active'")
                active_loans = cursor.fetchone()['count']
                
                # Due today
                cursor.execute(
                    """SELECT COUNT(*) as count FROM installments 
                       WHERE DATE(due_date) = DATE('now') AND paid_status = 'unpaid'"""
                )
                due_today = cursor.fetchone()['count']
                
                # Overdue
                cursor.execute(
                    """SELECT COUNT(*) as count FROM installments 
                       WHERE DATE(due_date) < DATE('now') AND paid_status = 'unpaid'"""
                )
                overdue = cursor.fetchone()['count']
                
                # Total revenue
                cursor.execute("SELECT SUM(amount_paid) as total FROM payments")
                total_revenue = cursor.fetchone()['total'] or 0
                
                return {
                    'total_customers': total_customers,
                    'active_loans': active_loans,
                    'due_today': due_today,
                    'overdue': overdue,
                    'total_revenue': total_revenue
                }
        except Exception as e:
            print(f"Get stats error: {e}")
            return {}
    
    def get_active_loans_report(self):
        """Get report of active loans"""
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(
                    """SELECT l.*, c.name, c.phone
                       FROM loans l
                       JOIN customers c ON l.customer_id = c.customer_id
                       WHERE l.status = 'active'
                       ORDER BY l.created_at DESC"""
                )
                loans = cursor.fetchall()
                return [dict(loan) for loan in loans]
        except Exception as e:
            print(f"Get active loans report error: {e}")
            return []
    
    def backup_database(self):
        """Create database backup"""
        try:
            import shutil
            from datetime import datetime
            from config.settings import BACKUP_DIRECTORY
            
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            backup_path = f"{BACKUP_DIRECTORY}/backup_{timestamp}.db"
            shutil.copy2(self.db_path, backup_path)
            return backup_path
        except Exception as e:
            print(f"Backup error: {e}")
            return None
