# Strings

## Definition

A string is an immutable sequence of characters.

## Explanation

Write strings in single, double or triple quotes. Join them with `+`, repeat them with `*`. A string cannot be changed in place; operations create new strings.

## Syntax

```python
text = "hello"
```

## Why and where it is used

Names, messages, file content and user input.

## Examples

Each program ends with its expected output.

- [`strings.py`](strings.py)

## Common mistakes

1. Trying `text[0] = 'H'`.
2. Joining a string and a number with `+`.
3. Forgetting to escape a quote inside the same quotes.

## Interview questions

**Q1. Are strings mutable?**

No.

**Q2. How do you find the length?**

`len(text)`.

**Q3. What is a raw string?**

A string prefixed with `r`, where backslashes are kept as they are.

## Coding exercises

1. Join first and last name.
2. Count the characters in a sentence.
3. Print a line of 30 dashes.
4. Count vowels in a word.
5. Check if two words are anagrams.
