"""Common list methods."""


def example_1():
    """Example 1: Adding."""
    print("--- Example 1: Adding ---")
    items = [1, 2]
    items.append(3)
    items.extend([4, 5])
    items.insert(0, 0)
    print(items)


def example_2():
    """Example 2: Removing."""
    print("--- Example 2: Removing ---")
    items = [10, 20, 30]
    items.remove(20)
    last = items.pop()
    print(items, last)


def example_3():
    """Example 3: Ordering."""
    print("--- Example 3: Ordering ---")
    items = [3, 1, 2]
    items.sort()
    print(items)
    items.reverse()
    print(items, items.index(1))


def main():
    """Run all the examples in order."""
    example_1()
    example_2()
    example_3()


if __name__ == "__main__":
    main()

# ------------------------------------------------------------
# Expected output:
# --- Example 1: Adding ---
# [0, 1, 2, 3, 4, 5]
# --- Example 2: Removing ---
# [10] 30
# --- Example 3: Ordering ---
# [1, 2, 3]
# [3, 2, 1] 2
