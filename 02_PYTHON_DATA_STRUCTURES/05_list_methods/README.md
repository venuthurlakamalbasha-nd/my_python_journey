# List Methods

## Definition

Methods that add, remove, search and order list items.

## Explanation

`append`, `extend`, `insert`, `remove`, `pop`, `index`, `count`, `sort`, `reverse`, `clear`, `copy`.

## Syntax

```python
items.method(arguments)
```

## Why and where it is used

Maintaining collections that change.

## Examples

Each program ends with its expected output.

- [`list_methods.py`](list_methods.py)

## Common mistakes

1. Writing `items = items.sort()`; `sort` returns None.
2. Using `append` when `extend` is needed.
3. Removing a value that is not there (`ValueError`).

## Interview questions

**Q1. `remove` vs `pop`?**

`remove` takes a value; `pop` takes an index and returns the item.

**Q2. `sort` vs `sorted`?**

`sort` changes the list; `sorted` returns a new one.

**Q3. `append` vs `extend`?**

One adds a single object; the other adds each item.

## Coding exercises

1. Build a to-do list with add and remove.
2. Sort names alphabetically.
3. Sort numbers in descending order.
4. Merge two lists.
5. Implement a stack with `append` and `pop`.
