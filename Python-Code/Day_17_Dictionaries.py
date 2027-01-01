
# Day 17: Dictionaries in Python

# Creating a dictionary
student = {
    "name": "Vaishnavi",
    "age": 20,
    "course": "Python",
    "city": "Pune"
}

print("Student Details:", student)

# Accessing values
print("Name:", student["name"])
print("Age:", student["age"])

# Adding a new key-value pair
student["email"] = "vaishnavi@example.com"
print("After adding email:", student)

# Updating a value
student["age"] = 21
print("After updating age:", student)

# Removing an item
student.pop("city")
print("After removing city:", student)

# Displaying all keys and values
for key, value in student.items():
    print(key, ":", value)
