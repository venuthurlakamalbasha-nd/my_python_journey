"""Nested lists and dictionaries."""


def example_1():
    """Example 1: Matrix."""
    print("--- Example 1: Matrix ---")
    grid = [[1, 2], [3, 4]]
    for row in grid:
        print(row, sum(row))


def example_2():
    """Example 2: List of records."""
    print("--- Example 2: List of records ---")
    students = [{"name": "A", "marks": 70}, {"name": "B", "marks": 85}]
    best = max(students, key=lambda s: s["marks"])
    print(best["name"])


def example_3():
    """Example 3: Dictionary of lists."""
    print("--- Example 3: Dictionary of lists ---")
    teams = {"red": ["Asha"]}
    teams.setdefault("blue", []).append("Ravi")
    print(teams)


def main():
    """Run all the examples in order."""
    example_1()
    example_2()
    example_3()


if __name__ == "__main__":
    main()

# ------------------------------------------------------------
# Expected output:
# --- Example 1: Matrix ---
# [1, 2] 3
# [3, 4] 7
# --- Example 2: List of records ---
# B
# --- Example 3: Dictionary of lists ---
# {'red': ['Asha'], 'blue': ['Ravi']}
