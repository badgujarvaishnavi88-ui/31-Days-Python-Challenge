# Day 29 – List Comprehensions in Python 🐍

Today, I learned about **List Comprehensions in Python**.

List comprehension provides a short and readable way to create a new list from an existing iterable.

Syntax:

```python
[expression for item in iterable if condition]
```

Example:

```python id="d93k52"
numbers = [1, 2, 3, 4, 5]

squares = [n * n for n in numbers]

print(squares)
```

Output:

```text id="q7ytf5"
[1, 4, 9, 16, 25]
```

List comprehensions help write concise and readable Python code.

Thanks to Fortune Cloud Technologies for this challenge!

#Python #ListComprehension #PythonProgramming #CodingChallenge #FortuneCloudTechnologies

---

# Day 30 – Iterators in Python 🐍

Today, I learned about **Iterators in Python**.

An iterator is an object that allows us to access elements one at a time.

Important functions:

- `iter()` – Returns an iterator from an iterable.
- `next()` – Returns the next item from an iterator.

Example:

```python id="c2v2zr"
numbers = [10, 20, 30]

my_iterator = iter(numbers)

print(next(my_iterator))
print(next(my_iterator))
print(next(my_iterator))
```

Output:

```text id="mp56ur"
10
20
30
```

Understanding iterators helps me learn how Python handles sequences of data.

Thanks to Fortune Cloud Technologies for this learning opportunity!

#Python #Iterators #PythonProgramming #LearningJourney #FortuneCloudTechnologies