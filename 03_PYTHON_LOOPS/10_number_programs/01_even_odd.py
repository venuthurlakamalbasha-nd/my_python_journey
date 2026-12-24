"""Even or odd. O(1)."""


def example_1():
    """Example 1: Input 4."""
    print("--- Example 1: Input 4 ---")
    n = 4
    print("Even" if n % 2 == 0 else "Odd")


def example_2():
    """Example 2: Input 7."""
    print("--- Example 2: Input 7 ---")
    n = 7
    print("Even" if n % 2 == 0 else "Odd")


def example_3():
    """Example 3: Input 0."""
    print("--- Example 3: Input 0 ---")
    n = 0
    print("Even" if n % 2 == 0 else "Odd")


def main():
    """Run all the examples in order."""
    example_1()
    example_2()
    example_3()


if __name__ == "__main__":
    main()

# ------------------------------------------------------------
# Expected output:
# --- Example 1: Input 4 ---
# Even
# --- Example 2: Input 7 ---
# Odd
# --- Example 3: Input 0 ---
# Even
