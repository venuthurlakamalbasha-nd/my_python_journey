"""with Statement and Context Managers examples."""


import tempfile
from pathlib import Path


def example_1():
    """Example 1: Two files."""
    print("--- Example 1: Two files ---")
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / 'notes.txt'
        path.write_text('data', encoding='utf-8')
        copy = Path(folder) / 'copy.txt'
        with open(path, encoding='utf-8') as source, open(copy, 'w', encoding='utf-8') as target:
            target.write(source.read())
        print(copy.read_text(encoding='utf-8'))


def example_2():
    """Example 2: Class based."""
    print("--- Example 2: Class based ---")
    class Section:
        def __enter__(self):
            print('Start')
            return self

        def __exit__(self, kind, value, trace):
            print('End')
            return False

    with Section():
        print('Working')


def example_3():
    """Example 3: contextlib."""
    print("--- Example 3: contextlib ---")
    from contextlib import contextmanager

    @contextmanager
    def tag(name):
        print(f'<{name}>')
        try:
            yield
        finally:
            print(f'</{name}>')

    with tag('b'):
        print('bold')


def main():
    """Run all the examples in order."""
    example_1()
    example_2()
    example_3()


if __name__ == "__main__":
    main()

# ------------------------------------------------------------
# Expected output:
# --- Example 1: Two files ---
# data
# --- Example 2: Class based ---
# Start
# Working
# End
# --- Example 3: contextlib ---
# <b>
# bold
# </b>
