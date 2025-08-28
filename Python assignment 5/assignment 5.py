# Assignment 5: Classes, Inheritance, and Polymorphism

# Part 1: Household Items

class Item:
    def __init__(self, name, brand, price):
        self.name = name
        self.brand = brand
        self.price = price
    
    def info(self):
        print(f"{self.name} by {self.brand} costs ${self.price}")

class Appliance(Item):
    def __init__(self, name, brand, price, power, color):
        super().__init__(name, brand, price)
        self.power = power
        self.color = color
    
    def appliance_info(self):
        print(f"{self.name} uses {self.power}W power and comes in {self.color} color")

# Objects
toaster = Appliance("Toaster", "Sunbeam", 35, 800, "Red")
blender = Appliance("Blender", "Oster", 60, 500, "Silver")

toaster.info()
toaster.appliance_info()
blender.info()
blender.appliance_info()

print("\n")

# Part 2: Simple Transport Polymorphism

class Transport:
    def move(self):
        pass

class Bicycle(Transport):
    def move(self):
        print("Bicycle pedals forward")

class Boat(Transport):
    def move(self):
        print("Boat sails across the water")

class Bus(Transport):
    def move(self):
        print("Bus drives down the street")

# Objects
bike = Bicycle()
boat = Boat()
bus = Bus()

# Polymorphism demo
for vehicle in [bike, boat, bus]:
    vehicle.move()
