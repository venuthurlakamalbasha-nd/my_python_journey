# Databases, SQL Fundamentals and SQLite

## Definition

A database stores organised data; SQL is the language used to work with it.

## Explanation

Data lives in tables of rows and columns. Core commands are CREATE, INSERT, SELECT, UPDATE and DELETE.

## Syntax

```python
CREATE TABLE t (id INTEGER PRIMARY KEY, name TEXT);
SELECT name FROM t WHERE id = 1 ORDER BY name;
```

## Why and where it is used

Storing and searching application data reliably.

## Examples

Each program ends with its expected output.

- [`sql_basics.py`](sql_basics.py)

## Common mistakes

1. Forgetting WHERE in UPDATE or DELETE.
2. Forgetting to commit changes.
3. Not closing the connection.

## Interview questions

**Q1. What is a primary key?**

A column that uniquely identifies a row.

**Q2. What is SQLite?**

A serverless database stored in a file, included with Python through sqlite3.

**Q3. What does CRUD mean?**

Create, read, update, delete.

## Coding exercises

1. Design a books table.
2. Write a query for marks above 50.
3. Count the rows.
