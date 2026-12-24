"""Frequently used string methods."""


def example_1():
    """Example 1: Cleaning."""
    print("--- Example 1: Cleaning ---")
    raw = "  Hello World  "
    print(raw.strip().lower())


def example_2():
    """Example 2: Split and join."""
    print("--- Example 2: Split and join ---")
    words = "red,green,blue".split(",")
    print(words)
    print(" | ".join(words))


def example_3():
    """Example 3: Search and check."""
    print("--- Example 3: Search and check ---")
    text = "banana"
    print(text.count("a"), text.find("z"))
    print("123".isdigit(), text.startswith("ba"))


def main():
    """Run all the examples in order."""
    example_1()
    example_2()
    example_3()


if __name__ == "__main__":
    main()

# ------------------------------------------------------------
# Expected output:
# --- Example 1: Cleaning ---
# hello world
# --- Example 2: Split and join ---
# ['red', 'green', 'blue']
# red | green | blue
# --- Example 3: Search and check ---
# 3 -1
# True True
