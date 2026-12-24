# Parameters and Arguments

## Definition

Parameters are names in the definition; arguments are values in the call.

## Explanation

Parameters are names in the definition; arguments are values in the call.

## Syntax

```python
def f(parameter):
    pass
f(argument)
```

## Why and where it is used

Organising code into reusable, testable pieces.

## Examples

Each program ends with its expected output.

- [`parameters.py`](parameters.py)

## Common mistakes

1. Passing the wrong number of values.
2. Confusing printing with returning.
3. Using a mutable object as a default.

## Interview questions

**Q1. What are parameters and arguments?**

Parameters are names in the definition; arguments are values in the call.

**Q2. Can parameter kinds be combined?**

Yes, in the order: positional, *args, keyword-only, **kwargs.

**Q3. When are default values evaluated?**

Once, when the function is defined.

## Coding exercises

1. Write a function for a shopping bill.
2. Write one that returns the largest of its inputs.
3. Write one that formats a student profile.
