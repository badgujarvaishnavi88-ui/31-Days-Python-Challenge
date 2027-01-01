
# Day 28: Lambda Functions in Python

# Normal function
def square(number):
    return number * number

print("Normal Function:", square(5))


# Lambda function
square_lambda = lambda number: number * number

print("Lambda Function:", square_lambda(5))


# Lambda with two arguments
addition = lambda a, b: a + b

print("Addition:", addition(10, 20))


# Lambda with conditional expression
check_even = lambda number: "Even" if number % 2 == 0 else "Odd"

print("Number Check:", check_even(8))


# Using lambda with sorted()
students = [("Amit", 75), ("Riya", 90), ("Neha", 85)]

students.sort(key=lambda student: student[1])

print("Sorted Students:", students)
