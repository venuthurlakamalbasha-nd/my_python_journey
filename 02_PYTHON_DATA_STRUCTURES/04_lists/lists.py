"""Creating and changing lists."""


def example_1():
    """Example 1: Access and update."""
    print("--- Example 1: Access and update ---")
    marks = [70, 80, 90]
    marks[0] = 75
    print(marks, marks[-1])


def example_2():
    """Example 2: Built-in functions."""
    print("--- Example 2: Built-in functions ---")
    marks = [75, 80, 90]
    print(len(marks), sum(marks), max(marks), min(marks))


def example_3():
    """Example 3: Loop with position."""
    print("--- Example 3: Loop with position ---")
    for number, city in enumerate(["Pune", "Delhi"], start=1):
        print(number, city)


def main():
    """Run all the examples in order."""
    example_1()
    example_2()
    example_3()


if __name__ == "__main__":
    main()

# ------------------------------------------------------------
# Expected output:
# --- Example 1: Access and update ---
# [75, 80, 90] 90
# --- Example 2: Built-in functions ---
# 3 245 90 75
# --- Example 3: Loop with position ---
# 1 Pune
# 2 Delhi
