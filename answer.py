class Smartphone:
    def __init__(self, brand, model, os, storage_gb):
        self.brand = brand
        self.model = model
        self.os = os
        self.storage_gb = storage_gb
    
    def info(self):
        return f"{self.brand} {self.model} runs on {self.os} and has {self.storage_gb}GB storage."
    
    def make_call(self, number):
        return f"{self.brand} {self.model} is calling {number}..."

# Inheriting from Smartphone - adding extra features to a flagship phone
class FlagshipSmartphone(Smartphone):
    def __init__(self, brand, model, os, storage_gb, camera_megapixels):
        super().__init__(brand, model, os, storage_gb)
        self.camera_megapixels = camera_megapixels

    def take_photo(self):
        return f"{self.brand} {self.model} takes a photo with {self.camera_megapixels}MP camera!"

# Create instances
phone1 = Smartphone("OnePlus", "Nord N10", "Android", 128)
phone2 = FlagshipSmartphone("Apple", "iPhone 14 Pro", "iOS", 256, 48)

print(phone1.info())
print(phone1.make_call("123-456-7890"))

print(phone2.info())
print(phone2.make_call("987-654-3210"))
print(phone2.take_photo())

class Vehicle:
    def move(self):
        pass  # abstract method to override

class Car(Vehicle):
    def move(self):
        print("Driving 🚗")

class Plane(Vehicle):
    def move(self):
        print("Flying ✈️")

class Boat(Vehicle):
    def move(self):
        print("Sailing 🚤")

vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    v.move()  # Polymorphic behavior - calls the right move() method
