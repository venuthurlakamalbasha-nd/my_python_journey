"""Creating, updating and swapping variables."""


def example_1():
    """Example 1: Create variables."""
    print("--- Example 1: Create variables ---")
    student_name = "Ravi"
    marks = 88
    print(student_name, marks)


def example_2():
    """Example 2: Update a value."""
    print("--- Example 2: Update a value ---")
    balance = 500
    balance = balance + 250
    print(balance)


def example_3():
    """Example 3: Swap values."""
    print("--- Example 3: Swap values ---")
    first, second = 5, 9
    first, second = second, first
    print(first, second)


def main():
    """Run all the examples in order."""
    example_1()
    example_2()
    example_3()


if __name__ == "__main__":
    main()

# ------------------------------------------------------------
# Expected output:
# --- Example 1: Create variables ---
# Ravi 88
# --- Example 2: Update a value ---
# 750
# --- Example 3: Swap values ---
# 9 5
