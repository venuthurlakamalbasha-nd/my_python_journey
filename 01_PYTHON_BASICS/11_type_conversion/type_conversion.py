"""Implicit and explicit type conversion."""


def example_1():
    """Example 1: Implicit."""
    print("--- Example 1: Implicit ---")
    result = 5 + 2.0
    print(result, type(result).__name__)


def example_2():
    """Example 2: Explicit."""
    print("--- Example 2: Explicit ---")
    age_text = "25"
    print(int(age_text) + 1)
    print("Age: " + str(30))


def example_3():
    """Example 3: Truthiness and truncation."""
    print("--- Example 3: Truthiness and truncation ---")
    print(bool(""), bool("False"))
    print(int(7.9), round(7.9))


def main():
    """Run all the examples in order."""
    example_1()
    example_2()
    example_3()


if __name__ == "__main__":
    main()

# ------------------------------------------------------------
# Expected output:
# --- Example 1: Implicit ---
# 7.0 float
# --- Example 2: Explicit ---
# 26
# Age: 30
# --- Example 3: Truthiness and truncation ---
# False True
# 7 8
