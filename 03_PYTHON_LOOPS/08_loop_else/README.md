# Loop else

## Definition

A loop's else block runs when the loop ends without break.

## Explanation

A loop's else block runs when the loop ends without break.

## Syntax

```python
for item in items:
    if condition:
        break
else:
    statements  # runs when there was no break
```

## Why and where it is used

Repeating work without copying code.

## Examples

Each program ends with its expected output.

- [`loop_else.py`](loop_else.py)

## Common mistakes

1. Thinking else runs only when the loop never executed.
2. Wrong indentation.
3. Using it where a clearer condition would do.

## Interview questions

**Q1. What does Loop else do?**

A loop's else block runs when the loop ends without break.

**Q2. Does it work in while loops?**

Yes.

**Q3. Where is it useful?**

Searching, filtering and drafting code.

## Coding exercises

1. Write a search using it.
2. Use it inside a while loop.
3. Explain in a comment how the flow changes.
