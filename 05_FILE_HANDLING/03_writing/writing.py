"""write() and writelines() examples."""


import tempfile
from pathlib import Path


def example_1():
    """Example 1: write."""
    print("--- Example 1: write ---")
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / 'notes.txt'
        with open(path, 'w', encoding='utf-8') as file:
            print(file.write('Python'))


def example_2():
    """Example 2: writelines."""
    print("--- Example 2: writelines ---")
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / 'notes.txt'
        with open(path, 'w', encoding='utf-8') as file:
            file.writelines(['red\n', 'blue\n'])
        print(path.read_text(encoding='utf-8'), end='')


def example_3():
    """Example 3: print to a file."""
    print("--- Example 3: print to a file ---")
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / 'notes.txt'
        with open(path, 'w', encoding='utf-8') as file:
            print('Total:', 50, file=file)
        print(path.read_text(encoding='utf-8'), end='')


def main():
    """Run all the examples in order."""
    example_1()
    example_2()
    example_3()


if __name__ == "__main__":
    main()

# ------------------------------------------------------------
# Expected output:
# --- Example 1: write ---
# 6
# --- Example 2: writelines ---
# red
# blue
# --- Example 3: print to a file ---
# Total: 50
