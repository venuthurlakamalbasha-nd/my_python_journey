"""Connection, Cursor and Creating Tables examples."""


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
    """Example 1: Cursor."""
    print("--- Example 1: Cursor ---")
    connection = new_db()
    cursor = connection.cursor()
    cursor.execute('SELECT name FROM students WHERE id = 1')
    print(cursor.fetchone())
    connection.close()


def example_2():
    """Example 2: Create table."""
    print("--- Example 2: Create table ---")
    connection = sqlite3.connect(':memory:')
    connection.execute('CREATE TABLE IF NOT EXISTS books (id INTEGER PRIMARY KEY, title TEXT)')
    print(connection.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall())
    connection.close()


def example_3():
    """Example 3: Create a database file."""
    print("--- Example 3: Create a database file ---")
    import tempfile
    from pathlib import Path
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / 'school.db'
        connection = sqlite3.connect(path)
        connection.execute('CREATE TABLE t (id INTEGER)')
        connection.close()
        print(path.exists())


def main():
    """Run all the examples in order."""
    example_1()
    example_2()
    example_3()


if __name__ == "__main__":
    main()

# ------------------------------------------------------------
# Expected output:
# --- Example 1: Cursor ---
# ('Asha',)
# --- Example 2: Create table ---
# [('books',)]
# --- Example 3: Create a database file ---
# True
