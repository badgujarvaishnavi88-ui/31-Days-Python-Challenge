
# Day 18: Sets in Python

# Creating a set
fruits = {"Apple", "Banana", "Mango", "Orange"}

print("Fruits:", fruits)

# Adding an element
fruits.add("Grapes")
print("After adding:", fruits)

# Removing an element
fruits.remove("Banana")
print("After removing:", fruits)

# Checking membership
print("Is Mango available?", "Mango" in fruits)

# Duplicate values are automatically removed
numbers = {10, 20, 30, 10, 20}

print("Numbers:", numbers)

# Set operations
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

print("Union:", a | b)
print("Intersection:", a & b)
print("Difference:", a - b)
