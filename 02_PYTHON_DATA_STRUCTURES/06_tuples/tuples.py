"""Tuple basics."""


def example_1():
    """Example 1: Create."""
    print("--- Example 1: Create ---")
    point = (3, 4)
    single = (5,)
    print(point, type(single).__name__)


def example_2():
    """Example 2: Unpack."""
    print("--- Example 2: Unpack ---")
    name, age = ("Ravi", 22)
    print(name, age)


def example_3():
    """Example 3: As a key."""
    print("--- Example 3: As a key ---")
    places = {(12.9, 77.6): "Office"}
    print(places[(12.9, 77.6)])


def main():
    """Run all the examples in order."""
    example_1()
    example_2()
    example_3()


if __name__ == "__main__":
    main()

# ------------------------------------------------------------
# Expected output:
# --- Example 1: Create ---
# (3, 4) tuple
# --- Example 2: Unpack ---
# Ravi 22
# --- Example 3: As a key ---
# Office
