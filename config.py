"""
Database configuration.
Update these values to match your local MySQL setup.
"""

DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "your_password",   # ← change this
    "database": "library_db",
}

# Fine rate in ₹ per overdue day
FINE_PER_DAY = 2.00

# Default loan period in days
LOAN_PERIOD_DAYS = 14
