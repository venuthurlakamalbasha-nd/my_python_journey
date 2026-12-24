# File Modes

## Definition

The mode says how a file will be used.

## Explanation

| Mode | Meaning |
|---|---|
| r | read; file must exist |
| w | write; empties or creates |
| a | append |
| x | create; fails if it exists |
| rb / wb | binary read / write |
| r+ | read and write, keeps content |
| w+ | read and write, empties first |
| a+ | read and append |

## Syntax

```python
open(path, 'a+', encoding='utf-8')
```

## Why and where it is used

Saving data so it remains after the program ends: logs, settings, reports.

## Examples

Each program ends with its expected output.

- [`file_modes.py`](file_modes.py)

## Common mistakes

1. Using `w` when `a` was intended.
2. Passing an encoding in binary mode.
3. Reading in `a+` without seeking to the start.

## Interview questions

**Q1. r+ vs w+?**

w+ empties the file; r+ does not.

**Q2. When to use x?**

To avoid overwriting.

**Q3. What does binary mode return?**

bytes.

## Coding exercises

1. Build a diary that appends.
2. Copy a binary file.
3. Show the x mode error.
