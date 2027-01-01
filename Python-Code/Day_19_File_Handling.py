
# Day 19: File Handling in Python

# Writing data into a file
with open("student.txt", "w") as file:
    file.write("Name: Vaishnavi\n")
    file.write("Course: Python Programming\n")
    file.write("Status: Learning Python")

print("Data written successfully!")

# Reading data from a file
with open("student.txt", "r") as file:
    content = file.read()

print("\nFile Content:")
print(content)

# Appending data to the file
with open("student.txt", "a") as file:
    file.write("\nGoal: Become a Python Developer")

print("\nData appended successfully!")

# Reading updated content
with open("student.txt", "r") as file:
    print("\nUpdated File Content:")
    print(file.read())
