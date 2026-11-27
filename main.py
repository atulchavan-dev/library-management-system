"""
Library Management System — Interactive CLI Application
Author: Atul Chavan

A menu-driven command-line interface that demonstrates:
  • Normalized MySQL schema (3NF)
  • INNER and LEFT JOINs with indexed columns
  • Input validation and database constraints
  • Issue / return workflows with due-date alerts and automatic fines
"""

import sys
from models import book, student, transaction
from utils.validators import (
    validate_email, validate_phone, validate_isbn,
    validate_positive_int, get_valid_input,
)
from utils.display import print_table


# ═══════════════════════════════════════════════════════════════
#  MENU DISPLAY
# ═══════════════════════════════════════════════════════════════
MAIN_MENU = """
╔══════════════════════════════════════════╗
║      LIBRARY MANAGEMENT SYSTEM          ║
╠══════════════════════════════════════════╣
║  1. Book Management                     ║
║  2. Student Management                  ║
║  3. Issue a Book                        ║
║  4. Return a Book                       ║
║  5. Overdue Books & Alerts              ║
║  6. Books Due Soon (next 3 days)        ║
║  7. Student Borrowing History           ║
║  0. Exit                                ║
╚══════════════════════════════════════════╝
"""

BOOK_MENU = """
  ┌─ Book Management ──────────────┐
  │  1. Add a Book                 │
  │  2. Search Books               │
  │  3. List All Books             │
  │  4. Update a Book              │
  │  5. Delete a Book              │
  │  0. Back                       │
  └────────────────────────────────┘
"""

STUDENT_MENU = """
  ┌─ Student Management ───────────┐
  │  1. Register a Student         │
  │  2. Search Students            │
  │  3. List All Students          │
  │  4. Update a Student           │
  │  5. Delete a Student           │
  │  0. Back                       │
  └────────────────────────────────┘
"""


# ═══════════════════════════════════════════════════════════════
#  BOOK MANAGEMENT
# ═══════════════════════════════════════════════════════════════
def handle_add_book():
    print("\n── Add a New Book ──")
    title = input("  Title       : ").strip()
    author = input("  Author      : ").strip()
    isbn = get_valid_input("  ISBN        : ", validate_isbn,
                           "Enter a valid 10 or 13 digit ISBN.")
    cat_id = get_valid_input("  Category ID : ", validate_positive_int,
                             "Enter a positive integer.")
    copies = get_valid_input("  Total Copies: ", validate_positive_int,
                             "Enter a positive integer.")
    try:
        bid = book.add_book(title, author, isbn, int(cat_id), int(copies))
        print(f"  ✓ Book added successfully (Book ID: {bid})")
    except Exception as e:
        print(f"  ✗ Error: {e}")


def handle_search_books():
    keyword = input("\n  Search (title / author): ").strip()
    results = book.search_books(keyword)
    print_table(results)


def handle_list_books():
    results = book.list_all_books()
    print_table(results)


def handle_update_book():
    bid = input("\n  Book ID to update: ").strip()
    print("  Leave blank to skip a field.")
    title = input("  New Title  : ").strip() or None
    author = input("  New Author : ").strip() or None
    kwargs = {}
    if title:
        kwargs["title"] = title
    if author:
        kwargs["author"] = author
    if kwargs:
        ok = book.update_book(int(bid), **kwargs)
        print("  ✓ Updated." if ok else "  ✗ No changes made.")
    else:
        print("  (nothing to update)")


def handle_delete_book():
    bid = input("\n  Book ID to delete: ").strip()
    try:
        ok = book.delete_book(int(bid))
        print("  ✓ Deleted." if ok else "  ✗ Book not found.")
    except Exception as e:
        print(f"  ✗ Cannot delete — {e}")


def book_menu():
    while True:
        print(BOOK_MENU)
        choice = input("  Enter choice: ").strip()
        if choice == "1":
            handle_add_book()
        elif choice == "2":
            handle_search_books()
        elif choice == "3":
            handle_list_books()
        elif choice == "4":
            handle_update_book()
        elif choice == "5":
            handle_delete_book()
        elif choice == "0":
            break
        else:
            print("  ✗ Invalid choice.")


# ═══════════════════════════════════════════════════════════════
#  STUDENT MANAGEMENT
# ═══════════════════════════════════════════════════════════════
def handle_add_student():
    print("\n── Register a New Student ──")
    name = input("  Name       : ").strip()
    email = get_valid_input("  Email      : ", validate_email,
                            "Enter a valid email address.")
    phone = get_valid_input("  Phone      : ", validate_phone,
                            "Enter a valid phone number (10–15 digits).")
    dept = input("  Department : ").strip()
    try:
        sid = student.add_student(name, email, phone, dept)
        print(f"  ✓ Student registered (Student ID: {sid})")
    except Exception as e:
        print(f"  ✗ Error: {e}")


def handle_search_students():
    keyword = input("\n  Search (name / email): ").strip()
    results = student.search_students(keyword)
    print_table(results)


def handle_list_students():
    results = student.list_all_students()
    print_table(results)


def handle_update_student():
    sid = input("\n  Student ID to update: ").strip()
    print("  Leave blank to skip a field.")
    name = input("  New Name  : ").strip() or None
    email = input("  New Email : ").strip() or None
    phone = input("  New Phone : ").strip() or None
    kwargs = {}
    if name:
        kwargs["name"] = name
    if email:
        kwargs["email"] = email
    if phone:
        kwargs["phone"] = phone
    if kwargs:
        ok = student.update_student(int(sid), **kwargs)
        print("  ✓ Updated." if ok else "  ✗ No changes made.")
    else:
        print("  (nothing to update)")


def handle_delete_student():
    sid = input("\n  Student ID to delete: ").strip()
    try:
        ok = student.delete_student(int(sid))
        print("  ✓ Deleted." if ok else "  ✗ Student not found.")
    except Exception as e:
        print(f"  ✗ Cannot delete — {e}")


def student_menu():
    while True:
        print(STUDENT_MENU)
        choice = input("  Enter choice: ").strip()
        if choice == "1":
            handle_add_student()
        elif choice == "2":
            handle_search_students()
        elif choice == "3":
            handle_list_students()
        elif choice == "4":
            handle_update_student()
        elif choice == "5":
            handle_delete_student()
        elif choice == "0":
            break
        else:
            print("  ✗ Invalid choice.")


# ═══════════════════════════════════════════════════════════════
#  ISSUE / RETURN
# ═══════════════════════════════════════════════════════════════
def handle_issue():
    print("\n── Issue a Book ──")
    sid = input("  Student ID: ").strip()
    bid = input("  Book ID   : ").strip()
    try:
        txn_id = transaction.issue_book(int(sid), int(bid))
        print(f"  ✓ Book issued! Transaction ID: {txn_id}")
    except ValueError as e:
        print(f"  ✗ {e}")
    except Exception as e:
        print(f"  ✗ Error: {e}")


def handle_return():
    print("\n── Return a Book ──")
    txn_id = input("  Transaction ID: ").strip()
    try:
        result = transaction.return_book(int(txn_id))
        print(f"  ✓ Book returned on {result['return_date']}")
        if result["overdue_days"] > 0:
            print(f"    Overdue by {result['overdue_days']} day(s)")
            print(f"    Fine: ₹{result['fine_amount']:.2f}")
        else:
            print("    No fine — returned on time!")
    except ValueError as e:
        print(f"  ✗ {e}")
    except Exception as e:
        print(f"  ✗ Error: {e}")


# ═══════════════════════════════════════════════════════════════
#  ALERTS & HISTORY
# ═══════════════════════════════════════════════════════════════
def handle_overdue():
    print("\n── Overdue Books ──")
    rows = transaction.get_overdue_books()
    if rows:
        print_table(rows, ["txn_id", "student_name", "book_title",
                           "due_date", "overdue_days", "estimated_fine"])
    else:
        print("  ✓ No overdue books!")


def handle_due_soon():
    print("\n── Books Due in Next 3 Days ──")
    rows = transaction.get_due_soon(within_days=3)
    if rows:
        print_table(rows, ["txn_id", "student_name", "book_title",
                           "due_date", "days_left"])
    else:
        print("  ✓ No books due in the next 3 days.")


def handle_history():
    sid = input("\n  Student ID: ").strip()
    rows = transaction.get_student_history(int(sid))
    print_table(rows)


# ═══════════════════════════════════════════════════════════════
#  MAIN LOOP
# ═══════════════════════════════════════════════════════════════
def main():
    print("\n  Welcome to the Library Management System!")
    while True:
        print(MAIN_MENU)
        choice = input("  Enter choice: ").strip()

        if choice == "1":
            book_menu()
        elif choice == "2":
            student_menu()
        elif choice == "3":
            handle_issue()
        elif choice == "4":
            handle_return()
        elif choice == "5":
            handle_overdue()
        elif choice == "6":
            handle_due_soon()
        elif choice == "7":
            handle_history()
        elif choice == "0":
            print("\n  Goodbye! 👋\n")
            sys.exit(0)
        else:
            print("  ✗ Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
