"""read(), readline() and readlines() examples."""


import tempfile
from pathlib import Path


def example_1():
    """Example 1: read."""
    print("--- Example 1: read ---")
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / 'notes.txt'
        path.write_text('one\ntwo\n', encoding='utf-8')
        with open(path, encoding='utf-8') as file:
            print(repr(file.read()))


def example_2():
    """Example 2: readline and readlines."""
    print("--- Example 2: readline and readlines ---")
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / 'notes.txt'
        path.write_text('a\nb\nc\n', encoding='utf-8')
        with open(path, encoding='utf-8') as file:
            print(file.readline().strip())
            print(file.readlines())


def example_3():
    """Example 3: Loop."""
    print("--- Example 3: Loop ---")
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / 'notes.txt'
        path.write_text('x\ny\n', encoding='utf-8')
        with open(path, encoding='utf-8') as file:
            for number, line in enumerate(file, 1):
                print(number, line.strip())


def main():
    """Run all the examples in order."""
    example_1()
    example_2()
    example_3()


if __name__ == "__main__":
    main()

# ------------------------------------------------------------
# Expected output:
# --- Example 1: read ---
# 'one\ntwo\n'
# --- Example 2: readline and readlines ---
# a
# ['b\n', 'c\n']
# --- Example 3: Loop ---
# 1 x
# 2 y
