"""
Formatting helpers for clean CLI table output.
"""


def print_table(rows: list[dict], columns: list[str] | None = None):
    """Pretty-print a list of dicts as a formatted table."""
    if not rows:
        print("  (no records found)")
        return

    if columns is None:
        columns = list(rows[0].keys())

    # Calculate column widths
    widths = {col: len(col) for col in columns}
    for row in rows:
        for col in columns:
            val = str(row.get(col, ""))
            widths[col] = max(widths[col], len(val))

    # Header
    header = " | ".join(col.ljust(widths[col]) for col in columns)
    separator = "-+-".join("-" * widths[col] for col in columns)
    print(f"  {header}")
    print(f"  {separator}")

    # Rows
    for row in rows:
        line = " | ".join(str(row.get(col, "")).ljust(widths[col])
                          for col in columns)
        print(f"  {line}")
    print()
