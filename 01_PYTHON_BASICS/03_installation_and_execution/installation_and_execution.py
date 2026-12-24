"""Checking the installation and running a script."""


def example_1():
    """Example 1: Major version."""
    print("--- Example 1: Major version ---")
    # sys holds information about the interpreter
    import sys
    print("Python major version:", sys.version_info.major)


def example_2():
    """Example 2: Version check."""
    print("--- Example 2: Version check ---")
    import sys
    print("Python 3 or newer:", sys.version_info >= (3, 0))


def example_3():
    """Example 3: How is this file running?."""
    print("--- Example 3: How is this file running? ---")
    # __name__ is "__main__" when the file is run directly
    print("Module name:", __name__)


def main():
    """Run all the examples in order."""
    example_1()
    example_2()
    example_3()


if __name__ == "__main__":
    main()

# ------------------------------------------------------------
# Expected output:
# --- Example 1: Major version ---
# Python major version: 3
# --- Example 2: Version check ---
# Python 3 or newer: True
# --- Example 3: How is this file running? ---
# Module name: __main__
