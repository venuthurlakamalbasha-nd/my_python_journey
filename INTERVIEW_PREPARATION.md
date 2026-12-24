# Python Interview Preparation

## Basics

**1. What is Python?**

A high-level, interpreted, dynamically typed, general-purpose language.

**2. Interpreted or compiled?**

Both steps happen in CPython: source is compiled to bytecode, then interpreted.

**3. What is PEP 8?**

The style guide for Python code.

**4. `==` vs `is`?**

`==` compares values; `is` compares identity.

**5. What are mutable and immutable types?**

Mutable objects (list, dict, set) can change in place; immutable ones (int, str, tuple) cannot.

**6. List vs tuple?**

A list is mutable; a tuple is immutable and can be a dictionary key if its items are hashable.

## Intermediate

**7. What are `*args` and `**kwargs`?**

Extra positional arguments as a tuple, and extra keyword arguments as a dict.

**8. What is the LEGB rule?**

Name lookup order: Local, Enclosing, Global, Built-in.

**9. What is a lambda?**

A small anonymous function containing one expression.

**10. Shallow vs deep copy?**

A shallow copy shares nested objects; a deep copy duplicates them recursively.

**11. What are the four pillars of OOP?**

Encapsulation, inheritance, polymorphism and abstraction.

**12. `@staticmethod` vs `@classmethod`?**

A class method receives the class as `cls`; a static method receives neither instance nor class.

**13. What does `with` do?**

Uses a context manager so that cleanup, such as closing a file, happens automatically.

## Advanced

**14. What is a decorator?**

A callable that takes a function or class and returns a replacement, often adding behaviour.

**15. What is a generator?**

A function using `yield` that produces values one at a time.

**16. What is a closure?**

A function that remembers variables from its enclosing scope.

**17. What is MRO?**

The order in which classes are searched for an attribute.

**18. What is the GIL?**

A lock in standard CPython builds that lets one thread run Python bytecode at a time. Newer free-threaded builds can disable it.

**19. Threading vs multiprocessing vs asyncio?**

Threads suit blocking I/O, processes suit CPU-heavy work, asyncio suits many cooperative I/O tasks.

**20. How do you prevent SQL injection?**

Use parameterised queries instead of building SQL with string formatting.
