# Day 27 – Encapsulation in Python 🐍

Today, I learned about **Encapsulation in Python**.

Encapsulation is an OOP concept that combines data and methods inside a class and controls how that data is accessed.

Key learnings:

- Protects internal data from unintended access.
- Uses methods to access or modify data.
- Python uses naming conventions such as `_variable` and name mangling with `__variable`.

Example:

```python id="q8d8q4"
class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    def show_balance(self):
        print("Balance:", self.__balance)

account = BankAccount(5000)
account.show_balance()
```

Encapsulation helps make code more organized and maintainable.

Thanks to Fortune Cloud Technologies for this challenge!

#Python #Encapsulation #OOP #PythonProgramming #FortuneCloudTechnologies

---

# Day 28 – Lambda Functions in Python 🐍

Today, I explored **Lambda Functions in Python**.

A lambda function is a small anonymous function that can contain a single expression.

Syntax:

```python id="1c2x4p"
lambda arguments: expression
```

Example:

```python id="p1m8wt"
square = lambda x: x * x

print(square(5))
```

Output:

```text id="i6k3wb"
25
```

Lambda functions are useful for writing short functions without using the `def` keyword.

Learning new concepts and improving my Python skills every day!

Thanks to Fortune Cloud Technologies for this opportunity.

#Python #LambdaFunctions #PythonProgramming #CodingChallenge #FortuneCloudTechnologies