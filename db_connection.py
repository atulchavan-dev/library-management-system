"""
Reusable MySQL connection helper.
Uses a context manager so every caller gets a clean cursor
and automatic commit / rollback.
"""

import mysql.connector
from mysql.connector import Error
from config import DB_CONFIG


def get_connection():
    """Return a new MySQL connection using settings from config.py."""
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        if conn.is_connected():
            return conn
    except Error as e:
        print(f"[ERROR] Could not connect to MySQL: {e}")
        raise


class DBCursor:
    """Context manager that yields a cursor, commits on success,
    and rolls back on failure."""

    def __init__(self):
        self.conn = None
        self.cursor = None

    def __enter__(self):
        self.conn = get_connection()
        self.cursor = self.conn.cursor(dictionary=True)
        return self.cursor

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type:
            self.conn.rollback()
        else:
            self.conn.commit()
        self.cursor.close()
        self.conn.close()
        return False          # do not suppress exceptions
