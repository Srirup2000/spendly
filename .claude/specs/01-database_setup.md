Spec Document
1. Overview
Replace the stub in database/db.py with a working SQLite implementation.
This step establishes the data layer foundation for the Spendly application.
All future features (authentication, profile, expense tracking) depend on this being correctly
implemented.
2. Depends on
Nothing — this is the first step.
3. Routes
● No new routes
● Existing placeholder routes in app.py remain unchanged
4. Database Schema
A. users
Column Type Constraints
id INTEGER Primary key,
autoincrement
name TEXT Not null
email TEXT Unique, not null
password_has
h TEXT Not null
created_at TEXT Default datetime('now')
B. expenses
Column Type Constraints
id INTEGER Primary key, autoincrement
user_id INTEGER Foreign key → users.id, not null
amount REAL Not null
category TEXT Not null
date TEXT Not null (YYYY-MM-DD format)
description TEXT Nullable
created_at TEXT Default datetime('now')
5. Functions to Implement (database/db.py)
A. get_db()
● Opens connection to spendly.db (or expense_tracker.db) in project root
● Sets:
○ row_factory = sqlite3.Row
○ PRAGMA foreign_keys = ON
● Returns the connection
B. init_db()
● Creates both tables using CREATE TABLE IF NOT EXISTS
● Safe to call multiple times
● Ensures schema is ready before app usage
C. seed_db()
● Checks if users table already contains data
○ If yes → return early (no duplication)
● Inserts one demo user:
○ name: Demo User
○ email: demo@spendly.com
