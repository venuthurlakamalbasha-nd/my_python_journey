"""Basic rules of Python syntax."""


def example_1():
    """Example 1: Block syntax."""
    print("--- Example 1: Block syntax ---")
    temperature = 30
    if temperature > 25:
        print("It is warm")


def example_2():
    """Example 2: Multi-line statement."""
    print("--- Example 2: Multi-line statement ---")
    # Brackets allow line continuation
    total = (
        10
        + 20
        + 30
    )
    print(total)


def example_3():
    """Example 3: Multiple assignment."""
    print("--- Example 3: Multiple assignment ---")
    x, y, z = 1, 2, 3
    print(x, y, z)


def main():
    """Run all the examples in order."""
    example_1()
    example_2()
    example_3()


if __name__ == "__main__":
    main()

# ------------------------------------------------------------
# Expected output:
# --- Example 1: Block syntax ---
# It is warm
# --- Example 2: Multi-line statement ---
# 60
# --- Example 3: Multiple assignment ---
# 1 2 3
