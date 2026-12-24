# write() and writelines()

## Definition

Methods that put content into a file.

## Explanation

`write` takes one string. `writelines` takes many strings and adds no newlines.

## Syntax

```python
file.write(text)
file.writelines(list_of_strings)
```

## Why and where it is used

Saving data so it remains after the program ends: logs, settings, reports.

## Examples

Each program ends with its expected output.

- [`writing.py`](writing.py)

## Common mistakes

1. Expecting automatic newlines.
2. Writing numbers without converting them.
3. Using `w` and losing old data.

## Interview questions

**Q1. What does write return?**

The number of characters written.

**Q2. Does writelines add newlines?**

No.

**Q3. What does w do to an existing file?**

Empties it.

## Coding exercises

1. Save five names.
2. Save a multiplication table.
3. Copy one file to another.
