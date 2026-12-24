"""Mutable and immutable behaviour."""


def example_1():
    """Example 1: Shared list."""
    print("--- Example 1: Shared list ---")
    first = [1]
    second = first
    second.append(2)
    print(first)


def example_2():
    """Example 2: New string."""
    print("--- Example 2: New string ---")
    name = "asha"
    upper = name.upper()
    print(name, upper)


def example_3():
    """Example 3: Inside a tuple."""
    print("--- Example 3: Inside a tuple ---")
    data = (1, [2])
    data[1].append(3)
    print(data)


def main():
    """Run all the examples in order."""
    example_1()
    example_2()
    example_3()


if __name__ == "__main__":
    main()

# ------------------------------------------------------------
# Expected output:
# --- Example 1: Shared list ---
# [1, 2]
# --- Example 2: New string ---
# asha ASHA
# --- Example 3: Inside a tuple ---
# (1, [2, 3])
