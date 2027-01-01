
# Day 30: Iterators in Python

# Creating a list
fruits = ["Apple", "Banana", "Mango", "Orange"]

# Creating an iterator
fruit_iterator = iter(fruits)

# Accessing elements using next()
print("First fruit:", next(fruit_iterator))
print("Second fruit:", next(fruit_iterator))
print("Third fruit:", next(fruit_iterator))
print("Fourth fruit:", next(fruit_iterator))


# Using iterator with a for loop
print("\nUsing For Loop:")

numbers = [10, 20, 30, 40]

for number in iter(numbers):
    print(number)


# Creating a custom iterator
class Count:

    def __iter__(self):
        self.number = 1
        return self

    def __next__(self):
        if self.number <= 5:
            value = self.number
            self.number += 1
            return value
        else:
            raise StopIteration


counter = iter(Count())

print("\nCustom Iterator:")

for number in counter:
    print(number)
