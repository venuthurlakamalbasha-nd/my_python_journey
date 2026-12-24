"""Introduction and open() examples."""


import tempfile
from pathlib import Path


def example_1():
    """Example 1: Create."""
    print("--- Example 1: Create ---")
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / 'notes.txt'
        with open(path, 'w', encoding='utf-8') as file:
            file.write('Hello')
        print(path.exists())


def example_2():
    """Example 2: Closed state."""
    print("--- Example 2: Closed state ---")
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / 'notes.txt'
        with open(path, 'w', encoding='utf-8') as file:
            print(file.closed)
        print(file.closed)


def example_3():
    """Example 3: File details."""
    print("--- Example 3: File details ---")
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / 'notes.txt'
        path.write_text('abc', encoding='utf-8')
        print(path.name, path.suffix, path.stat().st_size)


def main():
    """Run all the examples in order."""
    example_1()
    example_2()
    example_3()


if __name__ == "__main__":
    main()

# ------------------------------------------------------------
# Expected output:
# --- Example 1: Create ---
# True
# --- Example 2: Closed state ---
# False
# True
# --- Example 3: File details ---
# notes.txt .txt 3
