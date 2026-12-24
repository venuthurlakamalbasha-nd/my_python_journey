"""Formatting output with print()."""


def example_1():
    """Example 1: Separator."""
    print("--- Example 1: Separator ---")
    print("24", "12", "2026", sep="-")


def example_2():
    """Example 2: End."""
    print("--- Example 2: End ---")
    print("Loading", end="... ")
    print("done")


def example_3():
    """Example 3: f-string."""
    print("--- Example 3: f-string ---")
    item, price = "Pen", 12.5
    print(f"{item} costs {price:.2f}")


def main():
    """Run all the examples in order."""
    example_1()
    example_2()
    example_3()


if __name__ == "__main__":
    main()

# ------------------------------------------------------------
# Expected output:
# --- Example 1: Separator ---
# 24-12-2026
# --- Example 2: End ---
# Loading... done
# --- Example 3: f-string ---
# Pen costs 12.50
