# Introduction and open()

## Definition

File handling means reading and writing data stored on disk.

## Explanation

`open()` returns a file object. Use `with` so the file is closed automatically. Give `encoding='utf-8'` for text.

## Syntax

```python
with open(path, mode, encoding='utf-8') as file:
    ...
```

## Why and where it is used

Saving data so it remains after the program ends: logs, settings, reports.

## Examples

Each program ends with its expected output.

- [`opening_files.py`](opening_files.py)

## Common mistakes

1. Forgetting to close a file.
2. Using a wrong path.
3. Leaving out the encoding.

## Interview questions

**Q1. What does open() return?**

A file object.

**Q2. Why use with?**

It closes the file even if an error occurs.

**Q3. What is the default mode?**

`r`, text reading.

## Coding exercises

1. Create a file with your name.
2. Print whether a file exists.
3. Print a file's size in bytes.
