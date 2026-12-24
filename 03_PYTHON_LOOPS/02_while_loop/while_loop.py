"""while loop examples."""


def example_1():
    """Example 1: Countdown."""
    print("--- Example 1: Countdown ---")
    count = 3
    while count > 0:
        print(count)
        count -= 1


def example_2():
    """Example 2: Doubling."""
    print("--- Example 2: Doubling ---")
    value = 1
    while value < 20:
        value *= 2
    print(value)


def example_3():
    """Example 3: Consume a list."""
    print("--- Example 3: Consume a list ---")
    tasks = ["a", "b"]
    while tasks:
        print("Done", tasks.pop(0))


def main():
    """Run all the examples in order."""
    example_1()
    example_2()
    example_3()


if __name__ == "__main__":
    main()

# ------------------------------------------------------------
# Expected output:
# --- Example 1: Countdown ---
# 3
# 2
# 1
# --- Example 2: Doubling ---
# 32
# --- Example 3: Consume a list ---
# Done a
# Done b
