"""
Input validators — prevent invalid or duplicate data
from corrupting the database.
"""

import re


def validate_email(email: str) -> bool:
    """Return True if the email matches a basic valid pattern."""
    pattern = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z]{2,}$"
    return bool(re.match(pattern, email))


def validate_phone(phone: str) -> bool:
    """Return True if the phone has 10–15 digits (optionally starting with +)."""
    pattern = r"^\+?\d{10,15}$"
    return bool(re.match(pattern, phone))


def validate_isbn(isbn: str) -> bool:
    """Return True if the ISBN is 10 or 13 characters (digits / hyphens)."""
    cleaned = isbn.replace("-", "")
    return cleaned.isdigit() and len(cleaned) in (10, 13)


def validate_positive_int(value: str) -> bool:
    """Return True if the string represents a positive integer."""
    return value.isdigit() and int(value) > 0


def get_valid_input(prompt: str, validator, error_msg: str) -> str:
    """Keep asking until the user provides valid input."""
    while True:
        value = input(prompt).strip()
        if validator(value):
            return value
        print(f"  ✗ {error_msg}")
