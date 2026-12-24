"""Keywords and identifier naming rules."""


def example_1():
    """Example 1: Check keywords."""
    print("--- Example 1: Check keywords ---")
    import keyword
    print(keyword.iskeyword("for"))
    print(keyword.iskeyword("total"))


def example_2():
    """Example 2: Valid identifiers."""
    print("--- Example 2: Valid identifiers ---")
    for name in ["total_marks", "2nd_value", "_count", "my-name"]:
        # isidentifier() checks the characters used
        print(name, name.isidentifier())


def example_3():
    """Example 3: Case sensitivity."""
    print("--- Example 3: Case sensitivity ---")
    age = 21
    Age = 45
    print(age, Age)


def main():
    """Run all the examples in order."""
    example_1()
    example_2()
    example_3()


if __name__ == "__main__":
    main()

# ------------------------------------------------------------
# Expected output:
# --- Example 1: Check keywords ---
# True
# False
# --- Example 2: Valid identifiers ---
# total_marks True
# 2nd_value False
# _count True
# my-name False
# --- Example 3: Case sensitivity ---
# 21 45
