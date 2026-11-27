-- ============================================================
-- Library Management System — Database Schema
-- Author : Atul Chavan
-- Database : MySQL 8.x
-- Description: Normalized relational schema (3NF) with indexes,
--              constraints, and stored procedures for a library
--              that manages 1,000+ book and student records.
-- ============================================================

CREATE DATABASE IF NOT EXISTS library_db;
USE library_db;

-- ────────────────────────────────────────────
-- TABLE: students
-- Stores registered student / member details.
-- ────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS students (
    student_id   INT            AUTO_INCREMENT PRIMARY KEY,
    name         VARCHAR(100)   NOT NULL,
    email        VARCHAR(150)   NOT NULL UNIQUE,
    phone        VARCHAR(15)    NOT NULL,
    department   VARCHAR(80)    NOT NULL,
    created_at   DATETIME       DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_student_name  (name),
    INDEX idx_student_email (email)
) ENGINE=InnoDB;

-- ────────────────────────────────────────────
-- TABLE: categories
-- Keeps book categories separate (2NF split).
-- ────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS categories (
    category_id   INT           AUTO_INCREMENT PRIMARY KEY,
    category_name VARCHAR(60)   NOT NULL UNIQUE
) ENGINE=InnoDB;

-- ────────────────────────────────────────────
-- TABLE: books
-- Core book catalogue with FK to categories.
-- ────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS books (
    book_id      INT            AUTO_INCREMENT PRIMARY KEY,
    title        VARCHAR(200)   NOT NULL,
    author       VARCHAR(150)   NOT NULL,
    isbn         VARCHAR(20)    NOT NULL UNIQUE,
    category_id  INT            NOT NULL,
    total_copies INT            NOT NULL DEFAULT 1,
    available_copies INT        NOT NULL DEFAULT 1,
    added_on     DATETIME       DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_book_category
        FOREIGN KEY (category_id) REFERENCES categories(category_id)
        ON UPDATE CASCADE ON DELETE RESTRICT,
    CONSTRAINT chk_copies
        CHECK (available_copies >= 0 AND available_copies <= total_copies),
    INDEX idx_book_title  (title),
    INDEX idx_book_author (author),
    INDEX idx_book_isbn   (isbn)
) ENGINE=InnoDB;

-- ────────────────────────────────────────────
-- TABLE: transactions
-- Tracks every issue / return with fine info.
-- ────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS transactions (
    txn_id       INT            AUTO_INCREMENT PRIMARY KEY,
    student_id   INT            NOT NULL,
    book_id      INT            NOT NULL,
    issue_date   DATE           NOT NULL,
    due_date     DATE           NOT NULL,
    return_date  DATE           DEFAULT NULL,
    fine_amount  DECIMAL(8,2)   DEFAULT 0.00,
    status       ENUM('ISSUED','RETURNED') DEFAULT 'ISSUED',
    CONSTRAINT fk_txn_student
        FOREIGN KEY (student_id) REFERENCES students(student_id)
        ON UPDATE CASCADE ON DELETE RESTRICT,
    CONSTRAINT fk_txn_book
        FOREIGN KEY (book_id) REFERENCES books(book_id)
        ON UPDATE CASCADE ON DELETE RESTRICT,
    INDEX idx_txn_student (student_id),
    INDEX idx_txn_book    (book_id),
    INDEX idx_txn_status  (status)
) ENGINE=InnoDB;

-- ────────────────────────────────────────────
-- STORED PROCEDURE: calculate_fine
-- Returns ₹2 per day for every day past due.
-- ────────────────────────────────────────────
DELIMITER $$
CREATE PROCEDURE calculate_fine(IN p_txn_id INT)
BEGIN
    DECLARE v_due  DATE;
    DECLARE v_days INT DEFAULT 0;
    DECLARE v_fine DECIMAL(8,2) DEFAULT 0.00;

    SELECT due_date INTO v_due
    FROM transactions WHERE txn_id = p_txn_id;

    SET v_days = DATEDIFF(CURDATE(), v_due);

    IF v_days > 0 THEN
        SET v_fine = v_days * 2.00;      -- ₹2 per overdue day
    END IF;

    UPDATE transactions
    SET fine_amount = v_fine
    WHERE txn_id = p_txn_id;

    SELECT v_fine AS fine;
END$$
DELIMITER ;
