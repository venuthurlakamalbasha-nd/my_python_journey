"""try, except, else and finally examples."""


def example_1():
    """Example 1: All four."""
    print("--- Example 1: All four ---")
    for text in ('5', 'x'):
        try:
            number = int(text)
        except ValueError:
            print('Invalid')
        else:
            print('Valid', number)
        finally:
            print('Checked')


def example_2():
    """Example 2: finally with return."""
    print("--- Example 2: finally with return ---")
    def get():
        try:
            return 'result'
        finally:
            print('cleanup')

    print(get())


def example_3():
    """Example 3: Retry."""
    print("--- Example 3: Retry ---")
    for attempt in ['abc', '42']:
        try:
            print(int(attempt))
            break
        except ValueError:
            print('Try again')


def main():
    """Run all the examples in order."""
    example_1()
    example_2()
    example_3()


if __name__ == "__main__":
    main()

# ------------------------------------------------------------
# Expected output:
# --- Example 1: All four ---
# Valid 5
# Checked
# Invalid
# Checked
# --- Example 2: finally with return ---
# cleanup
# result
# --- Example 3: Retry ---
# Try again
# 42
