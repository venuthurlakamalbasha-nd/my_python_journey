"""The built-in data types."""


def example_1():
    """Example 1: Numbers."""
    print("--- Example 1: Numbers ---")
    for number in (10, 2.5, 3 + 4j):
        print(number, type(number).__name__)


def example_2():
    """Example 2: Collections."""
    print("--- Example 2: Collections ---")
    for item in ([1, 2], (1, 2), {1, 2}, {"a": 1}):
        print(type(item).__name__, item)


def example_3():
    """Example 3: Float precision."""
    print("--- Example 3: Float precision ---")
    import math
    print(0.1 + 0.2)
    print(math.isclose(0.1 + 0.2, 0.3))


def main():
    """Run all the examples in order."""
    example_1()
    example_2()
    example_3()


if __name__ == "__main__":
    main()

# ------------------------------------------------------------
# Expected output:
# --- Example 1: Numbers ---
# 10 int
# 2.5 float
# (3+4j) complex
# --- Example 2: Collections ---
# list [1, 2]
# tuple (1, 2)
# set {1, 2}
# dict {'a': 1}
# --- Example 3: Float precision ---
# 0.30000000000000004
# True
