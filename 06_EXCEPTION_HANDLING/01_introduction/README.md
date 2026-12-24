# Introduction: Syntax Errors vs Exceptions

## Definition

A syntax error stops code from being parsed; an exception happens while it runs.

## Explanation

A syntax error stops code from being parsed; an exception happens while it runs.

## Syntax

```python
try:
    risky()
except SomeError:
    recover()
```

## Why and where it is used

Keeping programs from crashing on bad input, missing files or failed operations.

## Examples

Each program ends with its expected output.

- [`introduction.py`](introduction.py)

## Common mistakes

1. Trying to catch a syntax error in the same file.
2. Using a bare `except:`.
3. Hiding errors with an empty handler.

## Interview questions

**Q1. What is an exception?**

An object describing an error at run time.

**Q2. Can syntax errors be caught?**

Only when code is compiled or imported at run time.

**Q3. What is a traceback?**

The report of where the error happened.

## Coding exercises

1. Trigger and catch a ZeroDivisionError.
2. Catch a NameError.
3. Read a traceback and explain it.
