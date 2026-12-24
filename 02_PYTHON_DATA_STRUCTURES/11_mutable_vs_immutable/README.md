# Mutable vs Immutable

## Definition

Mutable objects can change after creation; immutable objects cannot.

## Explanation

Mutable: list, dict, set. Immutable: int, float, str, tuple, frozenset.

## Syntax

```python
items.append(x)  # changes the same object
```

## Why and where it is used

It explains surprises when two names share one object.

## Examples

Each program ends with its expected output.

- [`mutability.py`](mutability.py)

## Common mistakes

1. Using a mutable default argument.
2. Expecting `+=` to change a string in place.
3. Thinking a tuple makes its contents immutable.

## Interview questions

**Q1. Is an int mutable?**

No.

**Q2. What happens when a list is passed to a function?**

The function receives the same object and can change it.

**Q3. Why must dict keys be hashable?**

Their hash must stay stable to find them.

## Coding exercises

1. Show aliasing with two list names.
2. Change a list inside a function.
3. Show that `upper` returns a new string.
4. Try to change a tuple and catch the error.
5. List which built-in types are hashable.
