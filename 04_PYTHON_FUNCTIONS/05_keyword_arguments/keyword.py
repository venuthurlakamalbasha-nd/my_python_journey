"""Keyword Arguments examples."""


def example_1():
    """Example 1: Any order."""
    print("--- Example 1: Any order ---")
    def show(name, age):
        print(name, age)

    show(age=20, name="Ravi")


def example_2():
    """Example 2: Mixed."""
    print("--- Example 2: Mixed ---")
    def order(item, qty, gift):
        print(item, qty, gift)

    order("Pen", qty=2, gift=False)


def example_3():
    """Example 3: Keyword only."""
    print("--- Example 3: Keyword only ---")
    def connect(*, host, port):
        print(f"{host}:{port}")

    connect(host="localhost", port=8000)


def main():
    """Run all the examples in order."""
    example_1()
    example_2()
    example_3()


if __name__ == "__main__":
    main()

# ------------------------------------------------------------
# Expected output:
# --- Example 1: Any order ---
# Ravi 20
# --- Example 2: Mixed ---
# Pen 2 False
# --- Example 3: Keyword only ---
# localhost:8000
