# Day 25 – Inheritance in Python 🐍

Today, I learned about **Inheritance in Python**.

Inheritance allows one class to acquire the properties and methods of another class.

Benefits:
- Code reusability
- Less code duplication
- Easy maintenance
- Better code organization

Example:

```python
class Animal:
    def eat(self):
        print("Animal is eating")

class Dog(Animal):
    def bark(self):
        print("Dog is barking")

dog = Dog()
dog.eat()
dog.bark()
```

Inheritance helps us build reusable and structured applications.

Thanks to Fortune Cloud Technologies for this challenge!

#Python #Inheritance #OOP #PythonProgramming #FortuneCloudTechnologies

---

# Day 26 – Polymorphism in Python 🐍

Today, I explored **Polymorphism in Python**.

Polymorphism means "many forms." It allows the same method or interface to behave differently depending on the object.

Example:

```python
class Dog:
    def sound(self):
        print("Bark")

class Cat:
    def sound(self):
        print("Meow")

for animal in [Dog(), Cat()]:
    animal.sound()
```

Output:

```text
Bark
Meow
```

Polymorphism makes code more flexible and reusable.

Another interesting concept learned in my OOP journey!

Thanks to Fortune Cloud Technologies for this opportunity.

#Python #Polymorphism #OOP #PythonProgramming #FortuneCloudTechnologies