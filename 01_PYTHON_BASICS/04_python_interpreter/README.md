# Python Interpreter

## Definition

The interpreter is the program that reads and runs Python code.

## Explanation

In the common CPython interpreter, source code is compiled to bytecode, and the Python Virtual Machine executes that bytecode. In interactive mode you see a `>>>` prompt and each result appears at once.

## Syntax

```python
# >>> 2 + 3
# 5
```

## Why and where it is used

It runs every Python program. Interactive mode is handy for testing ideas.

## Examples

Run these numbered programs. Each file ends with its expected output.

- [`interpreter.py`](interpreter.py)

## Common mistakes

1. Expecting a script to show a value without `print()`.
2. Saving the `>>>` prompt inside a `.py` file.
3. Assuming all syntax errors appear only when that line runs. They stop the file before it starts.

## Interview questions

**Q1. What is bytecode?**

A lower-level form of your code that the virtual machine runs.

**Q2. What is CPython?**

The reference implementation of Python, written in C.

**Q3. What is a REPL?**

Read, Evaluate, Print, Loop: the interactive prompt.

## Coding exercises

1. Use `eval` to calculate `"6 * 7"`.
2. Compile and run a line that prints your name.
3. Explain bytecode in two sentences as comments.
