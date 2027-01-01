
# Day 20: Exception Handling in Python

# Example 1: Handling division by zero
try:
    num1 = 10
    num2 = 0

    result = num1 / num2
    print("Result:", result)

except ZeroDivisionError:
    print("Error: Cannot divide by zero!")

# Example 2: Handling invalid input
try:
    age = int(input("Enter your age: "))
    print("Your age is:", age)

except ValueError:
    print("Error: Please enter a valid number!")

# Example 3: Finally block
try:
    print("Program is running.")

except Exception:
    print("Something went wrong.")

finally:
    print("Program execution completed.")
