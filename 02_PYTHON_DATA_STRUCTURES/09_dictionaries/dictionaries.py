"""Working with dictionaries."""


def example_1():
    """Example 1: Read and write."""
    print("--- Example 1: Read and write ---")
    student = {"name": "Asha", "marks": 90}
    student["city"] = "Pune"
    print(student)
    print(student.get("age", "unknown"))


def example_2():
    """Example 2: Loop."""
    print("--- Example 2: Loop ---")
    for item, price in {"pen": 10, "book": 50}.items():
        print(item, price)


def example_3():
    """Example 3: Count words."""
    print("--- Example 3: Count words ---")
    counts = {}
    for word in "to be or not to be".split():
        counts[word] = counts.get(word, 0) + 1
    print(counts)


def main():
    """Run all the examples in order."""
    example_1()
    example_2()
    example_3()


if __name__ == "__main__":
    main()

# ------------------------------------------------------------
# Expected output:
# --- Example 1: Read and write ---
# {'name': 'Asha', 'marks': 90, 'city': 'Pune'}
# unknown
# --- Example 2: Loop ---
# pen 10
# book 50
# --- Example 3: Count words ---
# {'to': 2, 'be': 2, 'or': 1, 'not': 1}
