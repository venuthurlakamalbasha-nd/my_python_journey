# Data Types

## Definition

A data type describes what kind of value an object holds and what you can do with it.

## Explanation

| Group | Types | Mutable? |
|-------|-------|----------|
| Numbers | int, float, complex | No |
| Boolean | bool | No |
| Text | str | No |
| Sequences | list / tuple, range | list yes, others no |
| Sets | set / frozenset | set yes, frozenset no |
| Mapping | dict | Yes |
| Nothing | NoneType | No |

## Syntax

```python
type(value)
isinstance(value, int)
```

## Why and where it is used

Choosing the right type makes programs correct and efficient.

## Examples

Run these numbered programs. Each file ends with its expected output.

- [`data_types.py`](data_types.py)

## Common mistakes

1. Adding a string to a number.
2. Expecting `0.1 + 0.2 == 0.3` to be True.
3. Writing `{}` for an empty set. It creates a dict.

## Interview questions

**Q1. `type` vs `isinstance`?**

`isinstance` also accepts subclasses.

**Q2. Is `bool` a subclass of `int`?**

Yes.

**Q3. What is `None`?**

The object that represents no value.

## Coding exercises

1. Print the types of five different values.
2. Compare floats using `math.isclose`.
3. Create an empty list, tuple, set and dict.
