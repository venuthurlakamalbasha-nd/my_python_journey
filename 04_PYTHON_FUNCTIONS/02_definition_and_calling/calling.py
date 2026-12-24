"""Function Definition and Calling examples."""


def example_1():
    """Example 1: Square."""
    print("--- Example 1: Square ---")
    def square(number):
        return number * number

    print(square(4))


def example_2():
    """Example 2: Reuse."""
    print("--- Example 2: Reuse ---")
    def line():
        print("-" * 8)

    line()
    print("Menu")
    line()


def example_3():
    """Example 3: Compose."""
    print("--- Example 3: Compose ---")
    def double(x):
        return x * 2

    print(double(double(5)))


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
# 16
# --- Example 2: Reuse ---
# --------
# Menu
# --------
# --- Example 3: Compose ---
# 20
