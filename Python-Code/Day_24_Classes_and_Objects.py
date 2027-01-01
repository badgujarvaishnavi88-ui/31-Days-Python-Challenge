
# Day 24: Classes and Objects in Python

# Creating a class
class Car:

    # Constructor
    def __init__(self, brand, model, color):
        self.brand = brand
        self.model = model
        self.color = color

    # Method
    def display_details(self):
        print("Brand:", self.brand)
        print("Model:", self.model)
        print("Color:", self.color)


# Creating objects
car1 = Car("Tata", "Nexon", "Black")
car2 = Car("Hyundai", "Creta", "White")

# Displaying object details
print("Car 1 Details:")
car1.display_details()

print("\nCar 2 Details:")
car2.display_details()

