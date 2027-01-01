
# Day 13: Loops in Python

# For Loop
print("For Loop:")

for i in range(1, 6):
    print(i)

# While Loop
print("While Loop:")

count = 1

while count <= 5:
    print(count)
    count += 1

# Practical Example: Multiplication Table
number = 5

print("Multiplication Table of", number)

for i in range(1, 11):
    print(number, "x", i, "=", number * i)
