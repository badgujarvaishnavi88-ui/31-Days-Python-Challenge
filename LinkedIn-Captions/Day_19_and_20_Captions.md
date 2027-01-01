# Day 19 – File Handling in Python 🐍

Today, I learned about **File Handling in Python**.

File handling allows us to create, read, write, and append data in files.

Common file modes:

- `r` – Read
- `w` – Write
- `a` – Append
- `x` – Create

Example:

```python
with open("student.txt", "w") as file:
    file.write("Hello Python!")

with open("student.txt", "r") as file:
    print(file.read())
```

File handling helps us store and manage data permanently.

Thanks to Fortune Cloud Technologies for this challenge!

#Python #FileHandling #PythonProgramming #CodingChallenge #FortuneCloudTechnologies

---

# Day 20 – Exception Handling in Python 🐍

Today, I learned about **Exception Handling in Python**.

Exception handling helps us manage runtime errors and prevent unexpected program termination.

Important keywords:

- `try` – Contains code that may cause an exception.
- `except` – Handles an exception.
- `else` – Executes when no exception occurs.
- `finally` – Executes whether an exception occurs or not.

Example:

```python
try:
    number = int(input("Enter a number: "))
    print(10 / number)

except ValueError:
    print("Please enter a valid number.")

except ZeroDivisionError:
    print("Cannot divide by zero.")

finally:
    print("Program completed.")
```

Learning how to handle errors makes programs more reliable.

Thanks to Fortune Cloud Technologies for this opportunity!

#Python #ExceptionHandling #PythonProgramming #LearningJourney #FortuneCloudTechnologies