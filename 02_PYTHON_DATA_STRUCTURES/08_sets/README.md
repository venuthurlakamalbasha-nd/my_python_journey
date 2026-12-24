# Sets

## Definition

A set is an unordered collection of unique, hashable items.

## Explanation

Duplicates are dropped. Sets support union `|`, intersection `&`, difference `-` and symmetric difference `^`.

## Syntax

```python
unique = {1, 2, 3}
empty = set()
```

## Why and where it is used

Removing duplicates and fast membership tests.

## Examples

Each program ends with its expected output.

- [`sets.py`](sets.py)

## Common mistakes

1. Using `{}` for an empty set.
2. Indexing a set.
3. Relying on the order of items.

## Interview questions

**Q1. Average membership cost?**

O(1).

**Q2. `remove` vs `discard`?**

`discard` does not fail when the item is missing.

**Q3. What is a frozenset?**

An immutable set.

## Coding exercises

1. Remove duplicates from a list.
2. Find common friends.
3. Find letters in one word but not another.
4. Check for a subset.
5. Count unique words in a sentence.
