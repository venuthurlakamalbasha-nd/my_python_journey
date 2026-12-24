"""pass examples."""


def example_1():
    """Example 1: In a loop."""
    print("--- Example 1: In a loop ---")
    for n in range(3):
        pass  # to be written later
    print("Loop finished")


def example_2():
    """Example 2: Empty function."""
    print("--- Example 2: Empty function ---")
    def later():
        pass

    print(later())


def example_3():
    """Example 3: In a condition."""
    print("--- Example 3: In a condition ---")
    for n in range(4):
        if n % 2 == 0:
            pass
        else:
            print(n)


def main():
    """Run all the examples in order."""
    example_1()
    example_2()
    example_3()


if __name__ == "__main__":
    main()

# ------------------------------------------------------------
# Expected output:
# --- Example 1: In a loop ---
# Loop finished
# --- Example 2: Empty function ---
# None
# --- Example 3: In a condition ---
# 1
# 3
