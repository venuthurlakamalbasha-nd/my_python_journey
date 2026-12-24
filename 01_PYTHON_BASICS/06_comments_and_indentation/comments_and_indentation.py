"""Comments, docstrings and indentation."""


def example_1():
    """Example 1: Comments."""
    print("--- Example 1: Comments ---")
    # This line is ignored
    print("Visible")  # an inline comment


def example_2():
    """Example 2: Docstring."""
    print("--- Example 2: Docstring ---")
    def add(first, second):
        """Return the sum of two numbers."""
        return first + second

    print(add.__doc__)


def example_3():
    """Example 3: Nested indentation."""
    print("--- Example 3: Nested indentation ---")
    age = 20
    has_ticket = True
    if age >= 18:
        if has_ticket:
            print("Entry allowed")


def main():
    """Run all the examples in order."""
    example_1()
    example_2()
    example_3()


if __name__ == "__main__":
    main()

# ------------------------------------------------------------
# Expected output:
# --- Example 1: Comments ---
# Visible
# --- Example 2: Docstring ---
# Return the sum of two numbers.
# --- Example 3: Nested indentation ---
# Entry allowed
