# Constants

## Definition

A constant is a value that should not change while the program runs.

## Explanation

Python does not enforce constants. By convention their names are written in capital letters. `typing.Final` lets type checkers warn about reassignment.

## Syntax

```python
MAX_USERS = 100
```

## Why and where it is used

For fixed settings such as tax rates, limits and conversion factors.

## Examples

Run these numbered programs. Each file ends with its expected output.

- [`constants.py`](constants.py)

## Common mistakes

1. Expecting Python to block reassignment.
2. Repeating a literal number instead of naming it.
3. Writing constants in lowercase.

## Interview questions

**Q1. Does Python have true constants?**

No, only a naming convention.

**Q2. What does `Final` do?**

Signals to type checkers that a name must not be reassigned. It is not enforced when running.

**Q3. Where are constants usually placed?**

At the top of a module.

## Coding exercises

1. Define `PI` and find a circle's area.
2. Define `GST_RATE` and bill an item.
3. Define `PASS_MARK` and test a score.
