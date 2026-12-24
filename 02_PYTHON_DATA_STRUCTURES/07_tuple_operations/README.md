# Tuple Operations

## Definition

Actions such as joining, repeating, slicing and searching tuples.

## Explanation

Each operation that looks like a change creates a new tuple. Tuples have two methods: `count` and `index`.

## Syntax

```python
a + b
a * 3
value in a
```

## Why and where it is used

Combining and querying fixed data.

## Examples

Each program ends with its expected output.

- [`tuple_operations.py`](tuple_operations.py)

## Common mistakes

1. Calling `append` on a tuple.
2. Adding a tuple to a list.
3. Using `index` for a missing value.

## Interview questions

**Q1. How many tuple methods exist?**

Two public ones: `count` and `index`.

**Q2. Can tuples be compared?**

Yes, item by item.

**Q3. How do you sort a tuple?**

`sorted(t)` returns a list.

## Coding exercises

1. Join two tuples.
2. Count repeated values.
3. Slice the middle three items.
4. Sort a tuple of names.
5. Find the position of the minimum.
