# Keywords and Identifiers

## Definition

Keywords are reserved words with a fixed meaning. Identifiers are the names you give to variables, functions and classes.

## Explanation

An identifier may contain letters, digits and underscores, cannot start with a digit, and cannot be a keyword. Use `snake_case` for variables and functions, and `PascalCase` for classes.

## Syntax

```python
student_name = "Asha"   # valid
# 2name = "x"           # invalid: starts with a digit
# class = 10            # invalid: keyword
```

## Why and where it is used

Good names make code readable.

## Examples

Run these numbered programs. Each file ends with its expected output.

- [`keywords_and_identifiers.py`](keywords_and_identifiers.py)

## Common mistakes

1. Using a keyword as a name.
2. Using names such as `list` or `str`, which hides the built-in.
3. Using unclear one-letter names everywhere.

## Interview questions

**Q1. Can a keyword be a variable name?**

No.

**Q2. Are `age` and `Age` the same?**

No.

**Q3. How do you list the keywords?**

`import keyword` then `keyword.kwlist`.

## Coding exercises

1. Test five names with `isidentifier()`.
2. Check whether `while` and `hello` are keywords.
3. Rename `x = 5000` to something meaningful for a salary.
