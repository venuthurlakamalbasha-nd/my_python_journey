"""Multiple except Blocks and Exceptions examples."""


def example_1():
    """Example 1: Separate."""
    print("--- Example 1: Separate ---")
    for value in ('0', 'a'):
        try:
            print(10 / int(value))
        except ValueError:
            print('Not a number')
        except ZeroDivisionError:
            print('Cannot divide by zero')


def example_2():
    """Example 2: Tuple."""
    print("--- Example 2: Tuple ---")
    try:
        {}['id']
    except (KeyError, IndexError) as error:
        print(type(error).__name__, error)


def example_3():
    """Example 3: In a loop."""
    print("--- Example 3: In a loop ---")
    for index in (0, 5):
        try:
            print([9][index])
        except IndexError:
            print('Out of range')


def main():
    """Run all the examples in order."""
    example_1()
    example_2()
    example_3()


if __name__ == "__main__":
    main()

# ------------------------------------------------------------
# Expected output:
# --- Example 1: Separate ---
# Cannot divide by zero
# Not a number
# --- Example 2: Tuple ---
# KeyError 'id'
# --- Example 3: In a loop ---
# 9
# Out of range
