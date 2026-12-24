"""Creating and combining strings."""


def example_1():
    """Example 1: Concatenation."""
    print("--- Example 1: Concatenation ---")
    first, last = "Asha", "Rao"
    print(first + " " + last)


def example_2():
    """Example 2: Repetition and length."""
    print("--- Example 2: Repetition and length ---")
    print("-" * 10)
    print(len("Python"))


def example_3():
    """Example 3: Loop over characters."""
    print("--- Example 3: Loop over characters ---")
    for letter in "abc":
        print(letter.upper())


def main():
    """Run all the examples in order."""
    example_1()
    example_2()
    example_3()


if __name__ == "__main__":
    main()

# ------------------------------------------------------------
# Expected output:
# --- Example 1: Concatenation ---
# Asha Rao
# --- Example 2: Repetition and length ---
# ----------
# 6
# --- Example 3: Loop over characters ---
# A
# B
# C
