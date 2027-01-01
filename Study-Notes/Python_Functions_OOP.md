# Python Functions and OOP

## 1. Functions

A function is a reusable block of code that performs a specific task.

Example:
```python
def greet():
    print("Hello, Vaishnavi!")

greet()


Function with Parameters
def add(a, b):    
    return a + bprint(add(10, 20))


## 2. Object-Oriented Programming (OOP)

OOP is a programming approach based on classes and objects.

Class : A class is a blueprint for creating objects.

Object : An object is an instance of a class.

Example:
class Student:
    def __init__(self, name):
        self.name = name

    def display(self):
        print(self.name)

student1 = Student("Vaishnavi")
student1.display()


## 3. Four Pillars of OOP
    1. Inheritance
    2. Polymorphism
    3. Encapsulation
    4. Abstraction