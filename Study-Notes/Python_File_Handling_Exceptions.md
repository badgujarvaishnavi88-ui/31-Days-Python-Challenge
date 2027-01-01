# Python File Handling and Exception Handling

## 1. File Handling

File handling allows us to create, read, write, and append files.

### Common File Modes

- r: Read
- w: Write
- a: Append
- x: Create

Example:
```python
with open("student.txt", "w") as file:
    file.write("Hello Python!")


## 2. Exception Handling

Exception handling manages runtime errors so that a program can continue safely when possible.

Keywords: 
- try: Contains code that may cause an error.
- except: Handles the error.
- else: Runs when no exception occurs.
- finally: Runs whether an exception occurs or not.

Example:
try:
    number = int(input("Enter a number: "))
    print(10 / number)

except ValueError:
    print("Please enter a valid number.")

except ZeroDivisionError:
    print("Cannot divide by zero.")

finally:
    print("Program completed.")