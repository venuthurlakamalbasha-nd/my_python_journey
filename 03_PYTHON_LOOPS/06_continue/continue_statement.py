"""continue examples."""


def example_1():
    """Example 1: Skip one."""
    print("--- Example 1: Skip one ---")
    for n in range(1, 6):
        if n == 3:
            continue
        print(n)


def example_2():
    """Example 2: Skip invalid."""
    print("--- Example 2: Skip invalid ---")
    for price in [10, -5, 20]:
        if price < 0:
            continue
        print(price)


def example_3():
    """Example 3: Skip spaces."""
    print("--- Example 3: Skip spaces ---")
    for char in "a b":
        if char == " ":
            continue
        print(char)


def main():
    """Run all the examples in order."""
    example_1()
    example_2()
    example_3()


if __name__ == "__main__":
    main()

# ------------------------------------------------------------
# Expected output:
# --- Example 1: Skip one ---
# 1
# 2
# 4
# 5
# --- Example 2: Skip invalid ---
# 10
# 20
# --- Example 3: Skip spaces ---
# a
# b
