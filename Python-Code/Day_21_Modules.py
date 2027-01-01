
# Day 21: Modules in Python

# Importing the math module
import math

number = 25

print("Square root:", math.sqrt(number))
print("Factorial:", math.factorial(5))
print("Power:", math.pow(2, 3))
print("Value of Pi:", math.pi)


# Importing the random module
import random

print("Random number:", random.randint(1, 10))


# Importing a specific function
from datetime import date

today = date.today()

print("Today's date:", today)
