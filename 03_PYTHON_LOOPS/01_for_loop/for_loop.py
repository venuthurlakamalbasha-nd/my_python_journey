"""for loop examples."""


def example_1():
    """Example 1: Count."""
    print("--- Example 1: Count ---")
    for n in range(1, 4):
        print(n)


def example_2():
    """Example 2: List."""
    print("--- Example 2: List ---")
    for fruit in ["fig", "kiwi"]:
        print(fruit)


def example_3():
    """Example 3: Total."""
    print("--- Example 3: Total ---")
    total = 0
    for price in [10, 20, 30]:
        total += price
    print(total)


def main():
    """Run all the examples in order."""
    example_1()
    example_2()
    example_3()


if __name__ == "__main__":
    main()

# ------------------------------------------------------------
# Expected output:
# --- Example 1: Count ---
# 1
# 2
# 3
# --- Example 2: List ---
# fig
# kiwi
# --- Example 3: Total ---
# 60
