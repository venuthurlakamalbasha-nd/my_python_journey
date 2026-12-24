"""Basic grid patterns."""


def example_1():
    """Example 1: Square."""
    print("--- Example 1: Square ---")
    for row in range(3):
        for col in range(3):
            print("*", end="")
        print()


def example_2():
    """Example 2: Hollow."""
    print("--- Example 2: Hollow ---")
    size = 4
    for row in range(size):
        for col in range(size):
            edge = row in (0, size - 1) or col in (0, size - 1)
            print("*" if edge else " ", end="")
        print()


def example_3():
    """Example 3: Checkerboard."""
    print("--- Example 3: Checkerboard ---")
    for row in range(3):
        for col in range(4):
            print((row + col) % 2, end="")
        print()


def main():
    """Run all the examples in order."""
    example_1()
    example_2()
    example_3()


if __name__ == "__main__":
    main()

# ------------------------------------------------------------
# Expected output:
# --- Example 1: Square ---
# ***
# ***
# ***
# --- Example 2: Hollow ---
# ****
# *  *
# *  *
# ****
# --- Example 3: Checkerboard ---
# 0101
# 1010
# 0101
