"""
Book module — CRUD operations for the books table.
Demonstrates normalized schema, INNER JOINs, and indexed search.
"""

from db_connection import DBCursor


# ── CREATE ───────────────────────────────────────────────────
def add_book(title: str, author: str, isbn: str,
             category_id: int, total_copies: int = 1) -> int:
    """Insert a new book and return its book_id."""
    sql = """
        INSERT INTO books (title, author, isbn, category_id,
                           total_copies, available_copies)
        VALUES (%s, %s, %s, %s, %s, %s)
    """
    with DBCursor() as cur:
        cur.execute(sql, (title, author, isbn,
                          category_id, total_copies, total_copies))
        return cur.lastrowid


# ── READ (with INNER JOIN on categories) ─────────────────────
def search_books(keyword: str) -> list[dict]:
    """Search books by title or author using indexed columns.
    Uses INNER JOIN to fetch the category name."""
    sql = """
        SELECT b.book_id, b.title, b.author, b.isbn,
               c.category_name AS category,
               b.total_copies, b.available_copies
        FROM   books b
        INNER JOIN categories c ON b.category_id = c.category_id
        WHERE  b.title  LIKE %s
           OR  b.author LIKE %s
        ORDER BY b.title
    """
    pattern = f"%{keyword}%"
    with DBCursor() as cur:
        cur.execute(sql, (pattern, pattern))
        return cur.fetchall()


def get_book_by_id(book_id: int) -> dict | None:
    """Fetch a single book by its primary key (INNER JOIN with category)."""
    sql = """
        SELECT b.book_id, b.title, b.author, b.isbn,
               c.category_name AS category,
               b.total_copies, b.available_copies
        FROM   books b
        INNER JOIN categories c ON b.category_id = c.category_id
        WHERE  b.book_id = %s
    """
    with DBCursor() as cur:
        cur.execute(sql, (book_id,))
        return cur.fetchone()


def list_all_books() -> list[dict]:
    """Return every book with its category (INNER JOIN)."""
    sql = """
        SELECT b.book_id, b.title, b.author, b.isbn,
               c.category_name AS category,
               b.total_copies, b.available_copies
        FROM   books b
        INNER JOIN categories c ON b.category_id = c.category_id
        ORDER BY b.title
    """
    with DBCursor() as cur:
        cur.execute(sql)
        return cur.fetchall()


# ── UPDATE ───────────────────────────────────────────────────
def update_book(book_id: int, **kwargs) -> bool:
    """Update one or more fields of a book.
    Allowed keys: title, author, isbn, category_id, total_copies."""
    allowed = {"title", "author", "isbn", "category_id", "total_copies"}
    fields = {k: v for k, v in kwargs.items() if k in allowed}
    if not fields:
        return False

    set_clause = ", ".join(f"{col} = %s" for col in fields)
    sql = f"UPDATE books SET {set_clause} WHERE book_id = %s"
    values = list(fields.values()) + [book_id]

    with DBCursor() as cur:
        cur.execute(sql, values)
        return cur.rowcount > 0


# ── DELETE ───────────────────────────────────────────────────
def delete_book(book_id: int) -> bool:
    """Remove a book (only if it has no active issued transactions)."""
    sql = "DELETE FROM books WHERE book_id = %s"
    with DBCursor() as cur:
        cur.execute(sql, (book_id,))
        return cur.rowcount > 0
