"""Using constants by naming convention."""


def example_1():
    """Example 1: Circle area."""
    print("--- Example 1: Circle area ---")
    PI = 3.14159
    radius = 2
    print(round(PI * radius ** 2, 2))


def example_2():
    """Example 2: Unit conversion."""
    print("--- Example 2: Unit conversion ---")
    CM_PER_INCH = 2.54
    print(10 * CM_PER_INCH)


def example_3():
    """Example 3: Final hint."""
    print("--- Example 3: Final hint ---")
    from typing import Final
    MAX_ATTEMPTS: Final = 3
    print("Attempts allowed:", MAX_ATTEMPTS)


def main():
    """Run all the examples in order."""
    example_1()
    example_2()
    example_3()


if __name__ == "__main__":
    main()

# ------------------------------------------------------------
# Expected output:
# --- Example 1: Circle area ---
# 12.57
# --- Example 2: Unit conversion ---
# 25.4
# --- Example 3: Final hint ---
# Attempts allowed: 3
