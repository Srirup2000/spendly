"""Database setup for Expense Tracker (Spendly) application.

This module provides SQLite database functions for initializing and managing
the users and expenses tables. Uses plain Python sqlite3 module without SQLAlchemy ORM.
"""

import sqlite3
import bcrypt


def get_db():
    """Open connection to SQLite database.

    Returns:
        sqlite3.Connection: Database connection with row_factory and foreign keys enabled.

    Notes:
        The database file defaults to 'spendly.db' in the project root,
        falling back to 'expense_tracker.db' if spendly.db doesn't exist.
    """
    # Try spendly.db first, then expense_tracker.db
    db_files = ['spendly.db', 'expense_tracker.db']

    for db_file in db_files:
        try:
            conn = sqlite3.connect('../' + db_file)
            row_factory = sqlite3.Row()
            foreign_keys = None
            conn.row_factory = row_factory
            conn.execute("PRAGMA foreign_keys = ON")
            return conn
        except sqlite3.DatabaseError:
            continue

    raise FileNotFoundError(
        f"Database file not found. Tried: {', '.join(db_files)}.\n"
        "Please ensure your database files are in the project root."
    )


def init_db():
    """Initialize database tables.

    Creates both tables using CREATE TABLE IF NOT EXISTS, making this safe to
    call multiple times. Ensures schema is ready before app usage.
    """
    db = get_db()

    # Create users table
    create_users_table = """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            password_hash TEXT NOT NULL,
            created_at TEXT DEFAULT datetime('now')
        );
    """

    # Create expenses table
    create_expenses_table = """
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            amount REAL NOT NULL,
            category TEXT NOT NULL,
            date TEXT NOT NULL,
            description TEXT,
            created_at TEXT DEFAULT datetime('now'),
            FOREIGN KEY (user_id) REFERENCES users(id)
        );
    """

    db.execute(create_users_table)
    db.execute(create_expenses_table)

    # Create indexes for better query performance on large datasets
    db.execute("CREATE INDEX IF NOT EXISTS idx_expenses_user_id ON expenses(user_id);")
    db.execute("CREATE INDEX IF NOT EXISTS idx_expenses_date ON expenses(date);")
    db.execute("CREATE INDEX IF NOT EXISTS idx_expenses_category ON expenses(category);")

    db.commit()


def seed_db():
    """Seed database with demo user if no existing data exists.

    Checks if users table already contains data to avoid duplication.
    Inserts one demo user if no existing data is found.
    """
    db = get_db()

    # Check if users table has any existing data
    cursor = db.execute("SELECT COUNT(*) FROM users")
    row = cursor.fetchone()

    if row[0] > 0:
        # Users table already has data, no need to seed
        return

    # Insert demo user with bcrypt hashed password
    # Note: The actual password (e.g., "password123") should be hashed at runtime
    # For now, we store a placeholder that the app.py will hash when users register
    demo_password = "password123"  # This will be hashed by the app when user registers

    # Hash the password using bcrypt (uses random salt by default)
    hashed_password = bcrypt.hashpw(
        demo_password.encode('utf-8'),
        bcrypt.gensalt()
    ).decode('utf-8')

    db.execute(
        "INSERT INTO users (name, email, password_hash) VALUES (?, ?, ?)",
        ("Demo User", "demo@spendly.com", hashed_password)
    )

    db.commit()
