# Nested Data Structures

## Definition

Collections that contain other collections.

## Explanation

Access inner values by chaining indexes or keys.

## Syntax

```python
data[0]["name"]
```

## Why and where it is used

Tables, JSON responses and grids.

## Examples

Each program ends with its expected output.

- [`nested.py`](nested.py)

## Common mistakes

1. Mixing up the order of indexes.
2. Assuming every record has the same keys.
3. Creating rows that share one list.

## Interview questions

**Q1. How do you access row 2, column 3?**

`grid[1][2]`.

**Q2. How do you loop over a grid?**

With nested loops.

**Q3. Can a set contain a list?**

No, lists are unhashable.

## Coding exercises

1. Print a 3x3 matrix.
2. Sum each row.
3. Find the topper in a list of students.
4. Group names by city.
5. Flatten a nested list.
