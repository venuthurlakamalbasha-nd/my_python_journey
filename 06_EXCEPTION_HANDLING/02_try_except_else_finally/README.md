# try, except, else and finally

## Definition

try holds risky code, except handles errors, else runs on success and finally always runs.

## Explanation

try holds risky code, except handles errors, else runs on success and finally always runs.

## Syntax

```python
try:
    ...
except Error:
    ...
else:
    ...
finally:
    ...
```

## Why and where it is used

Keeping programs from crashing on bad input, missing files or failed operations.

## Examples

Each program ends with its expected output.

- [`try_blocks.py`](try_blocks.py)

## Common mistakes

1. Putting too much code in try.
2. Using a bare `except:`.
3. Hiding errors with an empty handler.

## Interview questions

**Q1. When does else run?**

When no exception occurs.

**Q2. Does finally run after return?**

Yes.

**Q3. Why use else?**

To keep success code outside try.

## Coding exercises

1. Safe integer input.
2. Safe division.
3. Print a message in finally.
