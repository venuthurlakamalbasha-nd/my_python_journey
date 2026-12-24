"""Default Arguments examples."""


def example_1():
    """Example 1: Default."""
    print("--- Example 1: Default ---")
    def greet(name="Guest"):
        print("Welcome", name)

    greet()
    greet("Meena")


def example_2():
    """Example 2: Interest."""
    print("--- Example 2: Interest ---")
    def interest(amount, rate=5):
        return amount * rate / 100

    print(interest(1000), interest(1000, 8))


def example_3():
    """Example 3: Safe list default."""
    print("--- Example 3: Safe list default ---")
    def add_item(item, bag=None):
        bag = [] if bag is None else bag
        bag.append(item)
        return bag

    print(add_item(1), add_item(2))


def main():
    """Run all the examples in order."""
    example_1()
    example_2()
    example_3()


if __name__ == "__main__":
    main()

# ------------------------------------------------------------
# Expected output:
# --- Example 1: Default ---
# Welcome Guest
# Welcome Meena
# --- Example 2: Interest ---
# 50.0 80.0
# --- Example 3: Safe list default ---
# [1] [2]
