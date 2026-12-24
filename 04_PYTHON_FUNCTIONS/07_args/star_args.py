"""Variable-Length Arguments: *args examples."""


def example_1():
    """Example 1: Sum."""
    print("--- Example 1: Sum ---")
    def total(*numbers):
        return sum(numbers)

    print(total(1, 2, 3), total())


def example_2():
    """Example 2: Inspect."""
    print("--- Example 2: Inspect ---")
    def show(*args):
        print(type(args).__name__, args)

    show("a", "b")


def example_3():
    """Example 3: With a fixed one."""
    print("--- Example 3: With a fixed one ---")
    def label(title, *items):
        for item in items:
            print(title, item)

    label("Fruit:", "fig", "date")


def main():
    """Run all the examples in order."""
    example_1()
    example_2()
    example_3()


if __name__ == "__main__":
    main()

# ------------------------------------------------------------
# Expected output:
# --- Example 1: Sum ---
# 6 0
# --- Example 2: Inspect ---
# tuple ('a', 'b')
# --- Example 3: With a fixed one ---
# Fruit: fig
# Fruit: date
