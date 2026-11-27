"""
Student module — CRUD operations for the students table.
"""

from db_connection import DBCursor


def add_student(name: str, email: str, phone: str,
                department: str) -> int:
    """Register a new student / member and return student_id."""
    sql = """
        INSERT INTO students (name, email, phone, department)
        VALUES (%s, %s, %s, %s)
    """
    with DBCursor() as cur:
        cur.execute(sql, (name, email, phone, department))
        return cur.lastrowid


def search_students(keyword: str) -> list[dict]:
    """Search students by name or email (indexed columns)."""
    sql = """
        SELECT student_id, name, email, phone, department
        FROM   students
        WHERE  name  LIKE %s
           OR  email LIKE %s
        ORDER BY name
    """
    pattern = f"%{keyword}%"
    with DBCursor() as cur:
        cur.execute(sql, (pattern, pattern))
        return cur.fetchall()


def get_student_by_id(student_id: int) -> dict | None:
    """Fetch a single student by primary key."""
    sql = "SELECT * FROM students WHERE student_id = %s"
    with DBCursor() as cur:
        cur.execute(sql, (student_id,))
        return cur.fetchone()


def list_all_students() -> list[dict]:
    """Return every registered student."""
    sql = "SELECT student_id, name, email, phone, department FROM students ORDER BY name"
    with DBCursor() as cur:
        cur.execute(sql)
        return cur.fetchall()


def update_student(student_id: int, **kwargs) -> bool:
    """Update one or more student fields.
    Allowed keys: name, email, phone, department."""
    allowed = {"name", "email", "phone", "department"}
    fields = {k: v for k, v in kwargs.items() if k in allowed}
    if not fields:
        return False

    set_clause = ", ".join(f"{col} = %s" for col in fields)
    sql = f"UPDATE students SET {set_clause} WHERE student_id = %s"
    values = list(fields.values()) + [student_id]

    with DBCursor() as cur:
        cur.execute(sql, values)
        return cur.rowcount > 0


def delete_student(student_id: int) -> bool:
    """Remove a student (only if no active issued books)."""
    sql = "DELETE FROM students WHERE student_id = %s"
    with DBCursor() as cur:
        cur.execute(sql, (student_id,))
        return cur.rowcount > 0
