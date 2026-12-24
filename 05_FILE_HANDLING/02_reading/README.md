# read(), readline() and readlines()

## Definition

Methods that get content from a file.

## Explanation

`read` returns everything, `readline` one line, `readlines` a list of lines. Looping over the file is best for large files.

## Syntax

```python
file.read()
file.readline()
file.readlines()
```

## Why and where it is used

Saving data so it remains after the program ends: logs, settings, reports.

## Examples

Each program ends with its expected output.

- [`reading.py`](reading.py)

## Common mistakes

1. Reading twice without `seek(0)`.
2. Forgetting that lines keep their newline.
3. Loading a huge file at once.

## Interview questions

**Q1. What is returned at end of file?**

An empty string.

**Q2. What does seek(0) do?**

Moves back to the start.

**Q3. Most memory-efficient way?**

Iterate over the file object.

## Coding exercises

1. Count lines.
2. Count words.
3. Print the longest line.
