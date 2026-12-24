"""Set operations. sorted() gives a stable print order."""


def example_1():
    """Example 1: Unique values."""
    print("--- Example 1: Unique values ---")
    numbers = [1, 2, 2, 3, 3]
    print(sorted(set(numbers)))


def example_2():
    """Example 2: Set algebra."""
    print("--- Example 2: Set algebra ---")
    python, java = {"Asha", "Ravi"}, {"Ravi", "Meena"}
    print(sorted(python | java))
    print(sorted(python & java), sorted(python - java))


def example_3():
    """Example 3: Add and discard."""
    print("--- Example 3: Add and discard ---")
    tags = {"a"}
    tags.add("b")
    tags.discard("z")
    print(sorted(tags), {"a"} <= tags)


def main():
    """Run all the examples in order."""
    example_1()
    example_2()
    example_3()


if __name__ == "__main__":
    main()

# ------------------------------------------------------------
# Expected output:
# --- Example 1: Unique values ---
# [1, 2, 3]
# --- Example 2: Set algebra ---
# ['Asha', 'Meena', 'Ravi']
# ['Ravi'] ['Asha']
# --- Example 3: Add and discard ---
# ['a', 'b'] True
