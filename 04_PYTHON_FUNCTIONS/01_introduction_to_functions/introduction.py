"""Introduction to Functions examples."""


def example_1():
    """Example 1: Built-in."""
    print("--- Example 1: Built-in ---")
    print(len("Python"), abs(-3))


def example_2():
    """Example 2: Own function."""
    print("--- Example 2: Own function ---")
    def greet():
        print("Hello")

    greet()
    greet()


def example_3():
    """Example 3: Docstring."""
    print("--- Example 3: Docstring ---")
    def info():
        """Show a message."""

    print(info.__doc__)


def main():
    """Run all the examples in order."""
    example_1()
    example_2()
    example_3()


if __name__ == "__main__":
    main()

# ------------------------------------------------------------
# Expected output:
# --- Example 1: Built-in ---
# 6 3
# --- Example 2: Own function ---
# Hello
# Hello
# --- Example 3: Docstring ---
# Show a message.
