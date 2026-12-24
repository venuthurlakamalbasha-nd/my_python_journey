# Nested Loop Patterns

## Definition

Using an outer loop for rows and an inner loop for columns.

## Explanation

Using an outer loop for rows and an inner loop for columns.

## Syntax

```python
for row in range(n):
    for col in range(n):
        print('*', end='')
    print()
```

## Why and where it is used

Repeating work without copying code.

## Examples

Each program ends with its expected output.

- [`patterns_intro.py`](patterns_intro.py)

## Common mistakes

1. Forgetting the newline after a row.
2. Using the wrong inner limit.
3. Mixing up rows and columns.

## Interview questions

**Q1. What does the outer loop control?**

Rows.

**Q2. What does end**

'' do?=Stops print from adding a newline.

**Q3. Time complexity?**

O(n^2).

## Coding exercises

1. Print a 5x5 square.
2. Print a hollow square.
3. Print a checkerboard.
