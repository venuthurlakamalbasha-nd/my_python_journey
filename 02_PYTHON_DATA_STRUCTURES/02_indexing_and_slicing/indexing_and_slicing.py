"""Indexing and slicing strings."""


def example_1():
    """Example 1: Indexing."""
    print("--- Example 1: Indexing ---")
    word = "Python"
    print(word[0], word[-1])


def example_2():
    """Example 2: Slicing."""
    print("--- Example 2: Slicing ---")
    date = "24-12-2026"
    print(date[:2], date[3:5], date[6:])


def example_3():
    """Example 3: Step."""
    print("--- Example 3: Step ---")
    word = "Python"
    # A step of -1 walks backwards
    print(word[::2], word[::-1])


def main():
    """Run all the examples in order."""
    example_1()
    example_2()
    example_3()


if __name__ == "__main__":
    main()

# ------------------------------------------------------------
# Expected output:
# --- Example 1: Indexing ---
# P n
# --- Example 2: Slicing ---
# 24 12 2026
# --- Example 3: Step ---
# Pto nohtyP
