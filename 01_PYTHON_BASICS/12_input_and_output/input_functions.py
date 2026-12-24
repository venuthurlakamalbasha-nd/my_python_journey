"""Reading input. Type a value and press Enter when asked."""


def example_1():
    """Example 1: Read text."""
    print("--- Example 1: Read text ---")
    name = input("Enter your name: ")
    print(f"Hello, {name}")


def example_2():
    """Example 2: Read an integer."""
    print("--- Example 2: Read an integer ---")
    age = int(input("Enter your age: "))
    print("Next year:", age + 1)


def example_3():
    """Example 3: Read two numbers."""
    print("--- Example 3: Read two numbers ---")
    first, second = input("Enter two numbers: ").split()
    print("Sum:", float(first) + float(second))


def main():
    """Run all the examples in order."""
    example_1()
    example_2()
    example_3()


if __name__ == "__main__":
    main()

# ------------------------------------------------------------
# Expected output (when you type: Asha, then 21, then 10 5.5;
# typed text is not repeated below):
# --- Example 1: Read text ---
# Enter your name: Hello, Asha
# --- Example 2: Read an integer ---
# Enter your age: Next year: 22
# --- Example 3: Read two numbers ---
# Enter two numbers: Sum: 15.5
