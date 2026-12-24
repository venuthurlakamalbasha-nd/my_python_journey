"""How the interpreter evaluates and runs code."""


def example_1():
    """Example 1: Evaluate an expression."""
    print("--- Example 1: Evaluate an expression ---")
    # eval() is safe here because we wrote the text ourselves
    print(eval("2 + 3 * 4"))


def example_2():
    """Example 2: Compile then execute."""
    print("--- Example 2: Compile then execute ---")
    code_object = compile("print('Running compiled code')", "demo", "exec")
    exec(code_object)


def example_3():
    """Example 3: Which interpreter."""
    print("--- Example 3: Which interpreter ---")
    import platform
    # Usually CPython
    print(platform.python_implementation())


def main():
    """Run all the examples in order."""
    example_1()
    example_2()
    example_3()


if __name__ == "__main__":
    main()

# ------------------------------------------------------------
# Expected output:
# --- Example 1: Evaluate an expression ---
# 14
# --- Example 2: Compile then execute ---
# Running compiled code
# --- Example 3: Which interpreter ---
# CPython
