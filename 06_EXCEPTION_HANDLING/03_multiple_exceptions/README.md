# Multiple except Blocks and Exceptions

## Definition

Different errors can have different handlers, or share one with a tuple.

## Explanation

Different errors can have different handlers, or share one with a tuple.

## Syntax

```python
except ValueError:
    ...
except (TypeError, KeyError) as error:
    ...
```

## Why and where it is used

Keeping programs from crashing on bad input, missing files or failed operations.

## Examples

Each program ends with its expected output.

- [`multiple_exceptions.py`](multiple_exceptions.py)

## Common mistakes

1. Placing a general handler before a specific one.
2. Using a bare `except:`.
3. Hiding errors with an empty handler.

## Interview questions

**Q1. How many except blocks can there be?**

Any number.

**Q2. How to share a handler?**

List types in a tuple.

**Q3. Which block runs?**

The first that matches.

## Coding exercises

1. Handle bad index and bad key.
2. Calculator with two handlers.
3. Print the error type name.
