"""Databases, SQL Fundamentals and SQLite examples."""


import sqlite3


def new_db():
    """Return an in-memory database with sample students."""
    connection = sqlite3.connect(":memory:")
    # id is filled in automatically by SQLite
    connection.execute(
        "CREATE TABLE students "
        "(id INTEGER PRIMARY KEY, name TEXT NOT NULL, marks INTEGER)"
    )
    # "?" placeholders keep the values separate from the SQL
    connection.executemany(
        "INSERT INTO students (name, marks) VALUES (?, ?)",
        [("Asha", 90), ("Ravi", 65)],
    )
    connection.commit()
    return connection


def example_1():
    """Example 1: Sort."""
    print("--- Example 1: Sort ---")
    connection = new_db()
    print(connection.execute('SELECT name FROM students ORDER BY name').fetchall())
    connection.close()


def example_2():
    """Example 2: Aggregate."""
    print("--- Example 2: Aggregate ---")
    connection = new_db()
    print(connection.execute('SELECT COUNT(*), AVG(marks) FROM students').fetchone())
    connection.close()


def example_3():
    """Example 3: Limit."""
    print("--- Example 3: Limit ---")
    connection = new_db()
    print(connection.execute('SELECT name FROM students ORDER BY marks DESC LIMIT 1').fetchone())
    connection.close()


def main():
    """Run all the examples in order."""
    example_1()
    example_2()
    example_3()


if __name__ == "__main__":
    main()

# ------------------------------------------------------------
# Expected output:
# --- Example 1: Sort ---
# [('Asha',), ('Ravi',)]
# --- Example 2: Aggregate ---
# (2, 77.5)
# --- Example 3: Limit ---
# ('Asha',)
