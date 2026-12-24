"""Positional Arguments examples."""


def example_1():
    """Example 1: Order matters."""
    print("--- Example 1: Order matters ---")
    def show(name, age):
        print(name, age)

    show("Ravi", 20)


def example_2():
    """Example 2: Subtraction."""
    print("--- Example 2: Subtraction ---")
    def subtract(a, b):
        return a - b

    print(subtract(10, 3), subtract(3, 10))


def example_3():
    """Example 3: Positional only."""
    print("--- Example 3: Positional only ---")
    def power(base, exp, /):
        return base ** exp

    print(power(2, 5))


def main():
    """Run all the examples in order."""
    example_1()
    example_2()
    example_3()


if __name__ == "__main__":
    main()

# ------------------------------------------------------------
# Expected output:
# --- Example 1: Order matters ---
# Ravi 20
# --- Example 2: Subtraction ---
# 7 -7
# --- Example 3: Positional only ---
# 32
