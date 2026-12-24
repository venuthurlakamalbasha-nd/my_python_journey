# range()

## Definition

range produces an immutable sequence of integers on demand.

## Explanation

range produces an immutable sequence of integers on demand.

## Syntax

```python
range(stop)
range(start, stop, step)
```

## Why and where it is used

Repeating work without copying code.

## Examples

Each program ends with its expected output.

- [`range_function.py`](range_function.py)

## Common mistakes

1. Expecting stop to be included.
2. Using floats.
3. Forgetting a negative step when counting down.

## Interview questions

**Q1. Does range build a list?**

No.

**Q2. Value of list(range(3))?**

[0, 1, 2].

**Q3. Can step be 0?**

No.

## Coding exercises

1. Print even numbers to 50.
2. Count down from 20.
3. Print multiples of 7.
