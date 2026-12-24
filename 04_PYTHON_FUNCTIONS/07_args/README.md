# Variable-Length Arguments: *args

## Definition

*args collects extra positional arguments into a tuple.

## Explanation

*args collects extra positional arguments into a tuple.

## Syntax

```python
def f(*args):
    pass
```

## Why and where it is used

Organising code into reusable, testable pieces.

## Examples

Each program ends with its expected output.

- [`star_args.py`](star_args.py)

## Common mistakes

1. Passing the wrong number of values.
2. Confusing printing with returning.
3. Using a mutable object as a default.

## Interview questions

**Q1. What are variable-length arguments: *args?**

*args collects extra positional arguments into a tuple.

**Q2. Can parameter kinds be combined?**

Yes, in the order: positional, *args, keyword-only, **kwargs.

**Q3. When are default values evaluated?**

Once, when the function is defined.

## Coding exercises

1. Write a function for a shopping bill.
2. Write one that returns the largest of its inputs.
3. Write one that formats a student profile.
