# String Methods

## Definition

Methods are built-in actions available on string objects.

## Explanation

Common methods: `upper`, `lower`, `strip`, `split`, `join`, `replace`, `find`, `count`, `startswith`, `isdigit`. They return new values.

## Syntax

```python
result = text.method(arguments)
```

## Why and where it is used

Cleaning and checking user input and file data.

## Examples

Each program ends with its expected output.

- [`string_methods.py`](string_methods.py)

## Common mistakes

1. Ignoring the returned value.
2. Using `index` when the text may be missing (`ValueError`).
3. Calling `join` on the list instead of the separator.

## Interview questions

**Q1. `find` vs `index`?**

`find` returns -1 when missing; `index` raises an error.

**Q2. What does `strip` remove?**

Leading and trailing whitespace by default.

**Q3. `split` vs `join`?**

One breaks a string into a list; the other builds a string from a list.

## Coding exercises

1. Capitalise each word of a title.
2. Count a letter in a sentence.
3. Replace spaces with hyphens.
4. Check that a PIN has only digits.
5. Reverse the order of words.
