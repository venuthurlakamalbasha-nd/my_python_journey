"""Operations on tuples."""


def example_1():
    """Example 1: Join and repeat."""
    print("--- Example 1: Join and repeat ---")
    print((1, 2) + (3,))
    print(("ha",) * 3)


def example_2():
    """Example 2: Count and index."""
    print("--- Example 2: Count and index ---")
    data = (1, 2, 2, 3)
    print(data.count(2), data.index(3))


def example_3():
    """Example 3: Compare and sort."""
    print("--- Example 3: Compare and sort ---")
    print((1, 5) < (2, 0))
    print(tuple(sorted((3, 1, 2))))


def main():
    """Run all the examples in order."""
    example_1()
    example_2()
    example_3()


if __name__ == "__main__":
    main()

# ------------------------------------------------------------
# Expected output:
# --- Example 1: Join and repeat ---
# (1, 2, 3)
# ('ha', 'ha', 'ha')
# --- Example 2: Count and index ---
# 2 3
# --- Example 3: Compare and sort ---
# True
# (1, 2, 3)
