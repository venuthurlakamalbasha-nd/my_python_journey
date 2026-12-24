"""Introduction: Syntax Errors vs Exceptions examples."""


def example_1():
    """Example 1: Runtime error."""
    print("--- Example 1: Runtime error ---")
    try:
        print(10 / 0)
    except ZeroDivisionError as error:
        print('Caught:', error)


def example_2():
    """Example 2: Syntax error."""
    print("--- Example 2: Syntax error ---")
    try:
        compile('if True print(1)', 'demo', 'exec')
    except SyntaxError:
        print('Invalid syntax')


def example_3():
    """Example 3: Type error."""
    print("--- Example 3: Type error ---")
    try:
        'a' + 1
    except TypeError:
        print('Cannot add text and number')


def main():
    """Run all the examples in order."""
    example_1()
    example_2()
    example_3()


if __name__ == "__main__":
    main()

# ------------------------------------------------------------
# Expected output:
# --- Example 1: Runtime error ---
# Caught: division by zero
# --- Example 2: Syntax error ---
# Invalid syntax
# --- Example 3: Type error ---
# Cannot add text and number
