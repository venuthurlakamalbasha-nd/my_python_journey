# Comments and Indentation

## Definition

A comment is a note that Python ignores. Indentation is the space at the start of a line that groups statements into blocks.

## Explanation

Comments start with `#`. A docstring is a string in triple quotes at the start of a module, function or class that documents it. PEP 8 recommends 4 spaces per indentation level.

## Syntax

```python
# single-line comment
def greet():
    """Docstring describing the function."""
    print("Hi")
```

## Why and where it is used

Comments explain why code exists. Indentation defines the structure of the program.

## Examples

Run these numbered programs. Each file ends with its expected output.

- [`comments_and_indentation.py`](comments_and_indentation.py)

## Common mistakes

1. Mixing tabs and spaces.
2. Indenting a line that is not inside a block.
3. Writing comments that repeat the code instead of explaining it.

## Interview questions

**Q1. Comment vs docstring?**

A comment is discarded; a docstring is stored and can be read with `__doc__`.

**Q2. What error does wrong indentation raise?**

`IndentationError`.

**Q3. How many spaces does PEP 8 recommend?**

Four.

## Coding exercises

1. Add comments to a program that adds two numbers.
2. Write a function with a docstring and print it.
3. Write a nested `if` with correct indentation.
