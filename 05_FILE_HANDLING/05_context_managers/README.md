# with Statement and Context Managers

## Definition

A context manager runs setup and cleanup around a block.

## Explanation

It defines `__enter__` and `__exit__`, or is built with `contextlib.contextmanager`.

## Syntax

```python
with manager() as value:
    ...
```

## Why and where it is used

Saving data so it remains after the program ends: logs, settings, reports.

## Examples

Each program ends with its expected output.

- [`context_managers.py`](context_managers.py)

## Common mistakes

1. Using the file after the block.
2. Returning True from `__exit__` by accident, which hides errors.
3. Leaving out try/finally in a generator-based manager.

## Interview questions

**Q1. Which methods are needed?**

`__enter__` and `__exit__`.

**Q2. When does __exit__ run?**

When the block ends, with or without an error.

**Q3. What can with manage?**

Files, locks, connections and more.

## Coding exercises

1. Time a block of code.
2. Manage two files in one with.
3. Write a manager that prints start and end.
