"""range() examples."""


def example_1():
    """Example 1: Stop."""
    print("--- Example 1: Stop ---")
    print(list(range(5)))


def example_2():
    """Example 2: Start and step."""
    print("--- Example 2: Start and step ---")
    print(list(range(2, 11, 2)))


def example_3():
    """Example 3: Backwards."""
    print("--- Example 3: Backwards ---")
    print(list(range(5, 0, -1)))


def main():
    """Run all the examples in order."""
    example_1()
    example_2()
    example_3()


if __name__ == "__main__":
    main()

# ------------------------------------------------------------
# Expected output:
# --- Example 1: Stop ---
# [0, 1, 2, 3, 4]
# --- Example 2: Start and step ---
# [2, 4, 6, 8, 10]
# --- Example 3: Backwards ---
# [5, 4, 3, 2, 1]
