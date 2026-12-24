# Tuples

## Definition

A tuple is an ordered, immutable collection.

## Explanation

Once created its slots cannot be reassigned. A one-item tuple needs a trailing comma.

## Syntax

```python
point = (x, y)
single = (value,)
```

## Why and where it is used

Fixed records such as coordinates, and returning several values.

## Examples

Each program ends with its expected output.

- [`tuples.py`](tuples.py)

## Common mistakes

1. Writing `(5)` and expecting a tuple.
2. Trying to assign to an element.
3. Unpacking into the wrong number of names.

## Interview questions

**Q1. Why use a tuple over a list?**

To protect data and use it as a dictionary key when its items are hashable.

**Q2. Can a tuple contain a list?**

Yes, and that list can still change.

**Q3. What is unpacking?**

Assigning items to separate names.

## Coding exercises

1. Swap values with a tuple.
2. Store and print a date as a tuple.
3. Find the largest item in a tuple.
4. Convert a list to a tuple.
5. Use tuples as keys for map locations.
