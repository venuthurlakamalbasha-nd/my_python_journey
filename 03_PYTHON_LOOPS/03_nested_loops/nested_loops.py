"""Nested loop examples."""


def example_1():
    """Example 1: Pairs."""
    print("--- Example 1: Pairs ---")
    for i in range(1, 3):
        for j in "ab":
            print(i, j)


def example_2():
    """Example 2: Grid."""
    print("--- Example 2: Grid ---")
    for row in range(1, 4):
        for col in range(1, 4):
            print(row * col, end=" ")
        print()


def example_3():
    """Example 3: Matrix total."""
    print("--- Example 3: Matrix total ---")
    total = 0
    for row in [[1, 2], [3, 4]]:
        for value in row:
            total += value
    print(total)


def main():
    """Run all the examples in order."""
    example_1()
    example_2()
    example_3()


if __name__ == "__main__":
    main()

# ------------------------------------------------------------
# Expected output:
# --- Example 1: Pairs ---
# 1 a
# 1 b
# 2 a
# 2 b
# --- Example 2: Grid ---
# 1 2 3
# 2 4 6
# 3 6 9
# --- Example 3: Matrix total ---
# 10
