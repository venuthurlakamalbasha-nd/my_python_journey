"""Exception Hierarchy and Built-in Exceptions examples."""


def example_1():
    """Example 1: Parents."""
    print("--- Example 1: Parents ---")
    print([c.__name__ for c in ZeroDivisionError.__mro__])


def example_2():
    """Example 2: Catch a parent."""
    print("--- Example 2: Catch a parent ---")
    try:
        [1][9]
    except LookupError as error:
        print(type(error).__name__)


def example_3():
    """Example 3: Built-ins."""
    print("--- Example 3: Built-ins ---")
    for action in (lambda: int('z'), lambda: len(5), lambda: ().x):
        try:
            action()
        except Exception as error:
            print(type(error).__name__)


def main():
    """Run all the examples in order."""
    example_1()
    example_2()
    example_3()


if __name__ == "__main__":
    main()

# ------------------------------------------------------------
# Expected output:
# --- Example 1: Parents ---
# ['ZeroDivisionError', 'ArithmeticError', 'Exception', 'BaseException', 'object']
# --- Example 2: Catch a parent ---
# IndexError
# --- Example 3: Built-ins ---
# ValueError
# TypeError
# AttributeError
