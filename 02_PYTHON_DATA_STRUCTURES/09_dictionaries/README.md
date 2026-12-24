# Dictionaries

## Definition

A dictionary maps unique keys to values.

## Explanation

Keys must be hashable. Insertion order is preserved (Python 3.7+).

## Syntax

```python
record = {"key": value}
```

## Why and where it is used

Records, lookups, counting and JSON-like data.

## Examples

Each program ends with its expected output.

- [`dictionaries.py`](dictionaries.py)

## Common mistakes

1. Reading a missing key with `[]` (`KeyError`).
2. Using a list as a key.
3. Adding or removing keys while looping over the dict.

## Interview questions

**Q1. `d[key]` vs `d.get(key)`?**

`get` returns None or a default when missing.

**Q2. Average lookup cost?**

O(1).

**Q3. How do you loop over pairs?**

`for k, v in d.items()`.

## Coding exercises

1. Store and print a student record.
2. Count letters in a word.
3. Find the key with the highest value.
4. Merge two dictionaries.
5. Build a phone book with search.
