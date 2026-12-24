# Variables

## Definition

A variable is a name that refers to a value.

## Explanation

A variable is created when you first assign to it. You can reassign it later, even with another type.

## Syntax

```python
variable_name = value
```

## Why and where it is used

To store data such as names, totals and settings so it can be reused.

## Examples

Run these numbered programs. Each file ends with its expected output.

- [`variables.py`](variables.py)

## Common mistakes

1. Using a variable before assigning it (`NameError`).
2. Writing `10 = x`.
3. Assuming `b = a` copies a list. Both names refer to the same object.

## Interview questions

**Q1. Do you declare the type?**

No.

**Q2. How do you swap two variables?**

`a, b = b, a`.

**Q3. What does `del x` do?**

Removes the name `x`.

## Coding exercises

1. Swap two city names.
2. Store length and width and print the area.
3. Increase a score by 10 and print it.
