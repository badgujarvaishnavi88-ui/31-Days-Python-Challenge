
# Day 29: List Comprehensions in Python

# Normal way using for loop
squares = []

for number in range(1, 6):
    squares.append(number * number)

print("Using For Loop:", squares)


# Using List Comprehension
squares = [number * number for number in range(1, 6)]

print("Using List Comprehension:", squares)


# List comprehension with condition
even_numbers = [number for number in range(1, 11) if number % 2 == 0]

print("Even Numbers:", even_numbers)


# Convert names to uppercase
names = ["vaishnavi", "amit", "riya"]

uppercase_names = [name.upper() for name in names]

print("Uppercase Names:", uppercase_names)
