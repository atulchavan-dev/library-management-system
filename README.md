# 📚 Library Management System

A **Python + MySQL** command-line application to manage a college library's book catalogue, student registrations, and issue/return workflows — with **due-date alerts** and **automatic fine calculation**.

## ✨ Features

| Feature | Description |
| --- | --- |
| **Normalized Schema (3NF)** | Separate `books`, `students`, `categories`, and `transactions` tables to minimize data redundancy |
| **CRUD Operations** | Add, search, list, update, and delete books and students |
| **Issue / Return Workflow** | Issue books to students, track due dates, and process returns |
| **Automatic Fine Calculation** | ₹2/day penalty for overdue books, calculated at return time |
| **Due-Date Alerts** | View all overdue books and books due in the next 3 days |
| **Borrowing History** | Full transaction history per student |
| **Input Validation** | Email, phone, and ISBN validation before database insertion |
| **Optimized Queries** | INNER and LEFT JOINs on indexed columns for fast search |

## 🗂 Project Structure

```
library-management-system/
├── main.py                   # CLI entry point (menu-driven)
├── config.py                 # Database connection settings
├── db_connection.py          # MySQL connector with context manager
├── requirements.txt          # Python dependencies
├── .gitignore
│
├── models/
│   ├── __init__.py
│   ├── book.py               # Book CRUD (INNER JOIN with categories)
│   ├── student.py            # Student CRUD
│   └── transaction.py        # Issue/Return, fines, alerts (LEFT JOIN)
│
├── utils/
│   ├── __init__.py
│   ├── validators.py         # Email, phone, ISBN validation
│   └── display.py            # CLI table formatter
│
└── schema/
    ├── database.sql           # Full schema with indexes & stored procedure
    └── sample_data.sql        # 20 books, 10 students, sample transactions
```

## 🛠 Tech Stack

- **Language:** Python 3.10+
- **Database:** MySQL 8.x
- **Connector:** `mysql-connector-python`

## 🚀 Setup & Installation

### 1. Clone the repository
```bash
git clone https://github.com/atulchavan-dev/library-management-system.git
cd library-management-system
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Set up the database
Make sure MySQL is running, then execute:
```bash
mysql -u root -p < schema/database.sql
mysql -u root -p < schema/sample_data.sql
```

### 4. Configure database credentials
Edit `config.py` and update your MySQL password:
```python
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "your_password",   # ← change this
    "database": "library_db",
}
```

### 5. Run the application
```bash
python main.py
```

## 📸 Usage

```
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
```

## 🗄 Database Design

### ER Diagram (Simplified)

```
┌─────────────┐       ┌──────────────┐       ┌────────────────┐
│  categories │       │    books     │       │  transactions  │
│─────────────│       │──────────────│       │────────────────│
│ category_id │◄──FK──│ category_id  │  FK──►│ book_id        │
│ category_   │       │ book_id (PK) │       │ student_id     │
│   name      │       │ title        │       │ txn_id (PK)    │
└─────────────┘       │ author       │       │ issue_date     │
                      │ isbn (UQ)    │       │ due_date       │
                      │ total_copies │       │ return_date    │
                      │ avail_copies │       │ fine_amount    │
                      └──────────────┘       │ status         │
                                             └───────┬────────┘
                                                     │ FK
                                             ┌───────▼────────┐
                                             │   students     │
                                             │────────────────│
                                             │ student_id(PK) │
                                             │ name           │
                                             │ email (UQ)     │
                                             │ phone          │
                                             │ department     │
                                             └────────────────┘
```

### Key SQL Concepts Used
- **Normalization (3NF):** Categories split into a separate table to avoid update anomalies
- **INNER JOIN:** Fetching books with their category names
- **LEFT JOIN:** Fetching overdue alerts and borrowing history (includes records even if related data is missing)
- **Indexes:** On `title`, `author`, `isbn`, `email`, `student_id`, `book_id` for fast lookups
- **Constraints:** `UNIQUE` on ISBN & email, `CHECK` on copy counts, `FOREIGN KEY` with cascade rules
- **Stored Procedure:** `calculate_fine()` for server-side fine computation

## 📝 License

This project is for academic and learning purposes.

## 👤 Author

**Atul Chavan**
- LinkedIn: [linkedin.com/in/atul-chavan-262019426](https://linkedin.com/in/atul-chavan-262019426)
- GitHub: [github.com/atulchavan-dev](https://github.com/atulchavan-dev)
