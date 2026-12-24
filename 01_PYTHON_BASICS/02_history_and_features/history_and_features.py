"""History and features of Python."""


def example_1():
    """Example 1: Creator."""
    print("--- Example 1: Creator ---")
    creator = "Guido van Rossum"
    print("Python was created by", creator)


def example_2():
    """Example 2: Dynamic typing."""
    print("--- Example 2: Dynamic typing ---")
    # The same name can refer to different types
    value = 10
    print(type(value).__name__)
    value = "ten"
    print(type(value).__name__)


def example_3():
    """Example 3: Rich standard library."""
    print("--- Example 3: Rich standard library ---")
    # math is included with Python
    import math
    print(math.sqrt(81))


def main():
    """Run all the examples in order."""
    example_1()
    example_2()
    example_3()


if __name__ == "__main__":
    main()

# ------------------------------------------------------------
# Expected output:
# --- Example 1: Creator ---
# Python was created by Guido van Rossum
# --- Example 2: Dynamic typing ---
# int
# str
# --- Example 3: Rich standard library ---
# 9.0
