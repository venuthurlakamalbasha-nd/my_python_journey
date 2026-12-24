"""Introduction to Python: your first programs."""


def example_1():
    """Example 1: Hello World."""
    print("--- Example 1: Hello World ---")
    # print() shows a value on the screen
    print("Hello, World!")


def example_2():
    """Example 2: Text and numbers together."""
    print("--- Example 2: Text and numbers together ---")
    # A comma prints items separated by a space
    print("Days in a week:", 7)


def example_3():
    """Example 3: A small calculation."""
    print("--- Example 3: A small calculation ---")
    # Store two values, then use them
    price = 40
    quantity = 3
    print("Total:", price * quantity)


def main():
    """Run all the examples in order."""
    example_1()
    example_2()
    example_3()


if __name__ == "__main__":
    main()

# ------------------------------------------------------------
# Expected output:
# --- Example 1: Hello World ---
# Hello, World!
# --- Example 2: Text and numbers together ---
# Days in a week: 7
# --- Example 3: A small calculation ---
# Total: 120
