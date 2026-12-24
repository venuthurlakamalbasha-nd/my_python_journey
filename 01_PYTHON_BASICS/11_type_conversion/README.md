# Type Conversion

## Definition

Type conversion changes a value from one type to another.

## Explanation

Implicit conversion happens automatically, for example int to float in arithmetic. Explicit conversion (casting) uses functions such as `int()`, `float()` and `str()`.

## Syntax

```python
int(x)
float(x)
str(x)
bool(x)
```

## Why and where it is used

Essential for user input, which always arrives as text.

## Examples

Run these numbered programs. Each file ends with its expected output.

- [`type_conversion.py`](type_conversion.py)

## Common mistakes

1. `int("3.5")` raises `ValueError`; use `float` first.
2. Assuming `bool("False")` is False. Any non-empty string is True.
3. Expecting `int()` to round. It cuts toward zero.

## Interview questions

**Q1. Implicit vs explicit?**

Automatic versus requested by the programmer.

**Q2. Which values are falsy?**

0, 0.0, empty containers, empty string, None and False.

**Q3. What is `int(-3.9)`?**

-3.

## Coding exercises

1. Convert `"45"` to int and add 5.
2. Convert a tuple to a list and append an item.
3. Predict `bool(" ")`, then run it.
