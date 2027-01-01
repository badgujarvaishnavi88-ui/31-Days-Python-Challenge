
# Day 25: Inheritance in Python

# Parent Class
class Animal:

    def eat(self):
        print("Animal is eating.")

    def sleep(self):
        print("Animal is sleeping.")


# Child Class
class Dog(Animal):

    def bark(self):
        print("Dog is barking.")


# Creating an object of child class
dog1 = Dog()

# Calling inherited methods
dog1.eat()
dog1.sleep()

# Calling child class method
dog1.bark()
