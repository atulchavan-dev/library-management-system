-- ============================================================
-- Sample data for Library Management System
-- Run AFTER schema/database.sql
-- ============================================================

USE library_db;

-- ── Categories ───────────────────────────────────────────────
INSERT INTO categories (category_name) VALUES
('Computer Science'),
('Mathematics'),
('Electronics'),
('Physics'),
('Literature'),
('Management');

-- ── Books (20 sample records) ────────────────────────────────
INSERT INTO books (title, author, isbn, category_id, total_copies, available_copies) VALUES
('Introduction to Algorithms',       'Thomas H. Cormen',     '9780262033848', 1, 5, 5),
('Clean Code',                       'Robert C. Martin',     '9780132350884', 1, 3, 3),
('Design Patterns',                  'Erich Gamma',          '9780201633610', 1, 2, 2),
('Database System Concepts',         'Abraham Silberschatz', '9780078022159', 1, 4, 4),
('The Pragmatic Programmer',         'David Thomas',         '9780135957059', 1, 3, 3),
('Python Crash Course',              'Eric Matthes',         '9781593279288', 1, 4, 4),
('Learning SQL',                     'Alan Beaulieu',        '9780596520830', 1, 3, 3),
('Operating System Concepts',        'Abraham Silberschatz', '9781119800361', 1, 3, 3),
('Computer Networks',                'Andrew S. Tanenbaum',  '9780132126953', 1, 2, 2),
('Head First Java',                  'Kathy Sierra',         '9780596009205', 1, 3, 3),
('Linear Algebra',                   'Gilbert Strang',       '9780980232776', 2, 3, 3),
('Calculus: Early Transcendentals',  'James Stewart',        '9781285741550', 2, 2, 2),
('Digital Electronics',              'Morris Mano',          '9780132774208', 3, 3, 3),
('Microprocessors & Microcontrollers','Ramesh Gaonkar',      '9789332549524', 3, 2, 2),
('University Physics',               'Hugh D. Young',        '9780321696861', 4, 3, 3),
('Concepts of Physics Vol 1',        'H. C. Verma',          '9788177091878', 4, 4, 4),
('The Great Gatsby',                 'F. Scott Fitzgerald',  '9780743273565', 5, 2, 2),
('To Kill a Mockingbird',            'Harper Lee',           '9780060935467', 5, 2, 2),
('Principles of Management',        'P. C. Tripathi',       '9789339204761', 6, 3, 3),
('Financial Management',            'I. M. Pandey',          '9789325982314', 6, 2, 2);

-- ── Students (10 sample records) ─────────────────────────────
INSERT INTO students (name, email, phone, department) VALUES
('Rahul Sharma',    'rahul.sharma@mgmu.ac.in',   '9876543210', 'Information Technology'),
('Priya Deshmukh',  'priya.deshmukh@mgmu.ac.in', '9876543211', 'Computer Science'),
('Amit Patil',      'amit.patil@mgmu.ac.in',     '9876543212', 'Electronics'),
('Sneha Kulkarni',  'sneha.kulkarni@mgmu.ac.in', '9876543213', 'Information Technology'),
('Rohan Jadhav',    'rohan.jadhav@mgmu.ac.in',   '9876543214', 'Mechanical'),
('Pooja Gaikwad',   'pooja.gaikwad@mgmu.ac.in',  '9876543215', 'Computer Science'),
('Vikram Singh',    'vikram.singh@mgmu.ac.in',    '9876543216', 'Information Technology'),
('Anjali More',     'anjali.more@mgmu.ac.in',     '9876543217', 'Electronics'),
('Suresh Wagh',     'suresh.wagh@mgmu.ac.in',     '9876543218', 'Mathematics'),
('Neha Chavan',     'neha.chavan@mgmu.ac.in',      '9876543219', 'Information Technology');

-- ── Sample Transactions ──────────────────────────────────────
-- (some returned, some still issued, some overdue)
INSERT INTO transactions (student_id, book_id, issue_date, due_date, return_date, fine_amount, status) VALUES
(1, 1, '2026-11-01', '2026-11-15', '2026-11-14', 0.00, 'RETURNED'),
(2, 6, '2026-11-05', '2026-11-19', '2026-11-21', 4.00, 'RETURNED'),
(3, 13, '2026-11-10', '2026-11-24', NULL, 0.00, 'ISSUED'),
(1, 4, '2026-11-12', '2026-11-26', NULL, 0.00, 'ISSUED'),
(4, 2, '2026-11-08', '2026-11-22', NULL, 0.00, 'ISSUED'),
(5, 11, '2026-11-15', '2026-11-29', NULL, 0.00, 'ISSUED');

-- Update available_copies to reflect issued books
UPDATE books SET available_copies = available_copies - 1 WHERE book_id IN (13, 4, 2, 11);
