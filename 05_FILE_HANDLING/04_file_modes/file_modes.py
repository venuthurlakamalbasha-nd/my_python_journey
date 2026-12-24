"""File Modes examples."""


import tempfile
from pathlib import Path


def example_1():
    """Example 1: w, a and r."""
    print("--- Example 1: w, a and r ---")
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / 'notes.txt'
        path.write_text('first\n', encoding='utf-8')
        with open(path, 'a', encoding='utf-8') as file:
            file.write('second\n')
        with open(path, 'r', encoding='utf-8') as file:
            print(file.read(), end='')


def example_2():
    """Example 2: x mode."""
    print("--- Example 2: x mode ---")
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / 'notes.txt'
        with open(path, 'x', encoding='utf-8') as file:
            file.write('new')
        try:
            open(path, 'x')
        except FileExistsError:
            print('Already exists')


def example_3():
    """Example 3: wb and rb."""
    print("--- Example 3: wb and rb ---")
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / 'notes.txt'
        with open(path, 'wb') as file:
            file.write(b'ABC')
        with open(path, 'rb') as file:
            print(file.read())


def example_4():
    """Example 4: r+."""
    print("--- Example 4: r+ ---")
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / 'notes.txt'
        path.write_text('hello', encoding='utf-8')
        with open(path, 'r+', encoding='utf-8') as file:
            file.write('J')
            file.seek(0)
            print(file.read())


def example_5():
    """Example 5: w+ and a+."""
    print("--- Example 5: w+ and a+ ---")
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / 'notes.txt'
        with open(path, 'w+', encoding='utf-8') as file:
            file.write('one')
            file.seek(0)
            print(file.read())
        with open(path, 'a+', encoding='utf-8') as file:
            file.write(' two')
            file.seek(0)
            print(file.read())


def main():
    """Run all the examples in order."""
    example_1()
    example_2()
    example_3()
    example_4()
    example_5()


if __name__ == "__main__":
    main()

# ------------------------------------------------------------
# Expected output:
# --- Example 1: w, a and r ---
# first
# second
# --- Example 2: x mode ---
# Already exists
# --- Example 3: wb and rb ---
# b'ABC'
# --- Example 4: r+ ---
# Jello
# --- Example 5: w+ and a+ ---
# one
# one two
