"""break examples."""


def example_1():
    """Example 1: Stop at a value."""
    print("--- Example 1: Stop at a value ---")
    for n in range(1, 10):
        if n == 4:
            break
        print(n)


def example_2():
    """Example 2: First match."""
    print("--- Example 2: First match ---")
    for name in ["Al", "Bea", "Cy"]:
        if name.startswith("B"):
            print("Found", name)
            break


def example_3():
    """Example 3: While True."""
    print("--- Example 3: While True ---")
    attempt = 0
    while True:
        attempt += 1
        if attempt == 3:
            break
    print(attempt)


def main():
    """Run all the examples in order."""
    example_1()
    example_2()
    example_3()


if __name__ == "__main__":
    main()

# ------------------------------------------------------------
# Expected output:
# --- Example 1: Stop at a value ---
# 1
# 2
# 3
# --- Example 2: First match ---
# Found Bea
# --- Example 3: While True ---
# 3
