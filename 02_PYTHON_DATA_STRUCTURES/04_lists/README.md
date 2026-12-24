# Lists

## Definition

A list is an ordered, mutable collection.

## Explanation

Lists can hold any types, allow duplicates and can grow or shrink.

## Syntax

```python
items = [value1, value2]
```

## Why and where it is used

Shopping carts, marks, queues of tasks.

## Examples

Each program ends with its expected output.

- [`lists.py`](lists.py)

## Common mistakes

1. Index out of range.
2. Changing a list while looping over it.
3. Writing `[[0] * 3] * 3`, which repeats one inner list.

## Interview questions

**Q1. Are lists mutable?**

Yes.

**Q2. How do you copy a list?**

`items.copy()` or `items[:]` (shallow).

**Q3. Cost of access by index?**

O(1).

## Coding exercises

1. Find the total of a list.
2. Find the largest item without `max`.
3. Remove duplicates keeping order.
4. Find the second largest value.
5. Rotate a list by two places.
