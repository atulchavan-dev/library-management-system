"""
Transaction module — Issue / Return workflow, due-date alerts,
and automatic fine calculation.
Uses LEFT JOIN to show books that may not yet be returned.
"""

from datetime import date, timedelta
from db_connection import DBCursor
from config import FINE_PER_DAY, LOAN_PERIOD_DAYS


# ── ISSUE A BOOK ──────────────────────────────────────────────
def issue_book(student_id: int, book_id: int) -> int:
    """Issue a book to a student.
    - Checks that the student exists.
    - Checks that copies are available.
    - Decrements available_copies.
    - Returns the new txn_id.
    """
    with DBCursor() as cur:
        # Verify student exists
        cur.execute("SELECT student_id FROM students WHERE student_id = %s",
                    (student_id,))
        if not cur.fetchone():
            raise ValueError(f"Student ID {student_id} does not exist.")

        # Verify book has available copies
        cur.execute("SELECT available_copies FROM books WHERE book_id = %s",
                    (book_id,))
        book = cur.fetchone()
        if not book:
            raise ValueError(f"Book ID {book_id} does not exist.")
        if book["available_copies"] <= 0:
            raise ValueError(f"No copies available for Book ID {book_id}.")

        # Check for duplicate active issue
        cur.execute("""
            SELECT txn_id FROM transactions
            WHERE student_id = %s AND book_id = %s AND status = 'ISSUED'
        """, (student_id, book_id))
        if cur.fetchone():
            raise ValueError("This book is already issued to the student.")

        # Create transaction
        issue_dt = date.today()
        due_dt = issue_dt + timedelta(days=LOAN_PERIOD_DAYS)
        cur.execute("""
            INSERT INTO transactions (student_id, book_id, issue_date, due_date)
            VALUES (%s, %s, %s, %s)
        """, (student_id, book_id, issue_dt, due_dt))
        txn_id = cur.lastrowid

        # Decrement available copies
        cur.execute("""
            UPDATE books SET available_copies = available_copies - 1
            WHERE book_id = %s
        """, (book_id,))

        return txn_id


# ── RETURN A BOOK ─────────────────────────────────────────────
def return_book(txn_id: int) -> dict:
    """Process a return: set return_date, calculate fine,
    update status, and increment available_copies.
    Returns a summary dict with fine info.
    """
    with DBCursor() as cur:
        cur.execute("""
            SELECT txn_id, student_id, book_id, due_date, status
            FROM transactions WHERE txn_id = %s
        """, (txn_id,))
        txn = cur.fetchone()

        if not txn:
            raise ValueError(f"Transaction ID {txn_id} not found.")
        if txn["status"] == "RETURNED":
            raise ValueError("This book has already been returned.")

        # Calculate fine
        today = date.today()
        overdue_days = (today - txn["due_date"]).days
        fine = max(0, overdue_days) * FINE_PER_DAY

        # Update transaction
        cur.execute("""
            UPDATE transactions
            SET return_date = %s, fine_amount = %s, status = 'RETURNED'
            WHERE txn_id = %s
        """, (today, fine, txn_id))

        # Increment available copies
        cur.execute("""
            UPDATE books SET available_copies = available_copies + 1
            WHERE book_id = %s
        """, (txn["book_id"],))

        return {
            "txn_id": txn_id,
            "return_date": str(today),
            "overdue_days": max(0, overdue_days),
            "fine_amount": fine,
        }


# ── DUE-DATE ALERTS ──────────────────────────────────────────
def get_overdue_books() -> list[dict]:
    """Return all currently issued books whose due date has passed.
    Uses LEFT JOIN so we can also see student and book details.
    """
    sql = """
        SELECT t.txn_id,
               s.student_id, s.name   AS student_name, s.email,
               b.book_id,   b.title  AS book_title,
               t.issue_date, t.due_date,
               DATEDIFF(CURDATE(), t.due_date) AS overdue_days,
               DATEDIFF(CURDATE(), t.due_date) * %s AS estimated_fine
        FROM   transactions t
        LEFT JOIN students s ON t.student_id = s.student_id
        LEFT JOIN books    b ON t.book_id    = b.book_id
        WHERE  t.status   = 'ISSUED'
          AND  t.due_date < CURDATE()
        ORDER BY overdue_days DESC
    """
    with DBCursor() as cur:
        cur.execute(sql, (FINE_PER_DAY,))
        return cur.fetchall()


def get_due_soon(within_days: int = 3) -> list[dict]:
    """Books due within the next N days (early warning)."""
    sql = """
        SELECT t.txn_id,
               s.name AS student_name, s.email,
               b.title AS book_title,
               t.due_date,
               DATEDIFF(t.due_date, CURDATE()) AS days_left
        FROM   transactions t
        LEFT JOIN students s ON t.student_id = s.student_id
        LEFT JOIN books    b ON t.book_id    = b.book_id
        WHERE  t.status = 'ISSUED'
          AND  t.due_date BETWEEN CURDATE() AND DATE_ADD(CURDATE(), INTERVAL %s DAY)
        ORDER BY t.due_date
    """
    with DBCursor() as cur:
        cur.execute(sql, (within_days,))
        return cur.fetchall()


# ── TRANSACTION HISTORY ───────────────────────────────────────
def get_student_history(student_id: int) -> list[dict]:
    """Full borrowing history for a student (LEFT JOIN with books)."""
    sql = """
        SELECT t.txn_id, b.title AS book_title,
               t.issue_date, t.due_date, t.return_date,
               t.fine_amount, t.status
        FROM   transactions t
        LEFT JOIN books b ON t.book_id = b.book_id
        WHERE  t.student_id = %s
        ORDER BY t.issue_date DESC
    """
    with DBCursor() as cur:
        cur.execute(sql, (student_id,))
        return cur.fetchall()
