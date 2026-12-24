# Input and Output Functions

## Definition

`input()` reads text from the user. `print()` displays output.

## Explanation

`input()` always returns a string. `print()` accepts `sep` and `end`. f-strings place values inside text.

## Syntax

```python
value = input("Prompt: ")
print(a, b, sep=" ", end="\n")
print(f"Value: {value}")
```

## Why and where it is used

Any interactive command-line program.

## Examples

Run these numbered programs. Each file ends with its expected output.

- [`output_functions.py`](output_functions.py)
- [`input_functions.py`](input_functions.py)

## Common mistakes

1. Doing arithmetic on input without converting it.
2. Forgetting the `f` before an f-string.
3. Not handling text typed where a number is expected (see exception handling).

## Interview questions

**Q1. What does `input()` return?**

A `str`.

**Q2. What does `end` do?**

Sets what is printed after the last item.

**Q3. How do you show two decimals?**

`f"{value:.2f}"`.

## Coding exercises

1. Ask for a name and greet the user.
2. Read two numbers and print their product.
3. Print a date as `dd-mm-yyyy` using `sep`.
