
# Day 23: Introduction to OOP in Python

# Creating a class
class Student:

    # Constructor
    def __init__(self, name, age, course):
        self.name = name
        self.age = age
        self.course = course

    # Creating a method
    def display_details(self):
        print("Student Name:", self.name)
        print("Student Age:", self.age)
        print("Course:", self.course)


# Creating an object
student1 = Student("Vaishnavi", 20, "Python")

# Calling the method
student1.display_details()
