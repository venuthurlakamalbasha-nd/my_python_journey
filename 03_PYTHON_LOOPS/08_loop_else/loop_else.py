"""Loop else examples."""


def example_1():
    """Example 1: Completes."""
    print("--- Example 1: Completes ---")
    for n in range(3):
        print(n)
    else:
        print("Completed")


def example_2():
    """Example 2: Search fails."""
    print("--- Example 2: Search fails ---")
    for n in [1, 3, 5]:
        if n % 2 == 0:
            break
    else:
        print("No even number")


def example_3():
    """Example 3: With while."""
    print("--- Example 3: With while ---")
    count = 0
    while count < 2:
        count += 1
    else:
        print("Condition became false")


def main():
    """Run all the examples in order."""
    example_1()
    example_2()
    example_3()


if __name__ == "__main__":
    main()

# ------------------------------------------------------------
# Expected output:
# --- Example 1: Completes ---
# 0
# 1
# 2
# Completed
# --- Example 2: Search fails ---
# No even number
# --- Example 3: With while ---
# Condition became false
