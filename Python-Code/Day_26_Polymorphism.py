
# Day 26: Polymorphism in Python

# Parent Class
class Animal:

    def sound(self):
        print("Animals make different sounds.")


# Child Class 1
class Dog(Animal):

    def sound(self):
        print("Dog barks: Woof Woof!")


# Child Class 2
class Cat(Animal):

    def sound(self):
        print("Cat meows: Meow Meow!")


# Creating objects
dog = Dog()
cat = Cat()

# Calling the same method
dog.sound()
cat.sound()


# Polymorphism using a function
def animal_sound(animal):
    animal.sound()


print("\nUsing a common function:")

animal_sound(dog)
animal_sound(cat)
