# String Indexing and Slicing

## Definition

Indexing picks one character; slicing picks a range.

## Explanation

Indexes start at 0. Negative indexes count from the end. A slice includes `start` and excludes `stop`.

## Syntax

```python
text[index]
text[start:stop:step]
```

## Why and where it is used

Extracting parts such as a year from a date.

## Examples

Each program ends with its expected output.

- [`indexing_and_slicing.py`](indexing_and_slicing.py)

## Common mistakes

1. Using an index equal to the length (`IndexError`).
2. Expecting `stop` to be included.
3. Forgetting that a negative step reverses direction.

## Interview questions

**Q1. How do you reverse a string?**

`text[::-1]`.

**Q2. Does slicing out of range fail?**

No, it returns what exists.

**Q3. What is `text[-1]`?**

The last character.

## Coding exercises

1. Print the first and last character.
2. Extract the month from `24-12-2026`.
3. Print every second character.
4. Reverse a word.
5. Check for a palindrome.
