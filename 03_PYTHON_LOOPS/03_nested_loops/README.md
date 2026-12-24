# Nested Loops

## Definition

A loop inside another loop.

## Explanation

A loop inside another loop.

## Syntax

```python
for i in a:
    for j in b:
        statements
```

## Why and where it is used

Repeating work without copying code.

## Examples

Each program ends with its expected output.

- [`nested_loops.py`](nested_loops.py)

## Common mistakes

1. Reusing the same loop variable.
2. Wrong indentation.
3. Ignoring the growth in running time.

## Interview questions

**Q1. Time for two loops of n?**

O(n^2).

**Q2. Which loop finishes first?**

The inner one.

**Q3. Does break exit both?**

No, only the loop containing it.

## Coding exercises

1. Print pairs from two lists.
2. Print tables 2 to 5.
3. Search a matrix.
