"""Parameters and Arguments examples."""


def example_1():
    """Example 1: One."""
    print("--- Example 1: One ---")
    def hello(name):
        print("Hi", name)

    hello("Asha")


def example_2():
    """Example 2: Two."""
    print("--- Example 2: Two ---")
    def add(a, b):
        return a + b

    print(add(2, 3))


def example_3():
    """Example 3: A list."""
    print("--- Example 3: A list ---")
    def average(values):
        return sum(values) / len(values)

    print(average([60, 80]))


def main():
    """Run all the examples in order."""
    example_1()
    example_2()
    example_3()


if __name__ == "__main__":
    main()

# ------------------------------------------------------------
# Expected output:
# --- Example 1: One ---
# Hi Asha
# --- Example 2: Two ---
# 5
# --- Example 3: A list ---
# 70.0
