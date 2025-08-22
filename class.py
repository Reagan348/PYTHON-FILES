class Smartphone:
    def __init__(self, brand, model, storage, battery):
        self.brand = brand
        self.model = model
        self.storage = storage  # in GB
        self.battery = battery  # in mAh
        self.is_on = False

    # Method to turn on the phone
    def power_on(self):
        self.is_on = True
        print(f"{self.brand} {self.model} is now ON.")

    # Method to turn off the phone
    def power_off(self):
        self.is_on = False
        print(f"{self.brand} {self.model} is now OFF.")

    # Method to show phone info
    def phone_info(self):
        print(f"Brand: {self.brand}")
        print(f"Model: {self.model}")
        print(f"Storage: {self.storage}GB")
        print(f"Battery: {self.battery}mAh")
        print(f"Status: {'ON' if self.is_on else 'OFF'}")

# Subclass demonstrating inheritance and polymorphism
class GamingPhone(Smartphone):
    def __init__(self, brand, model, storage, battery, cooling_system):
        super().__init__(brand, model, storage, battery)  # Initialize base class
        self.cooling_system = cooling_system

    # Overriding phone_info to include cooling system
    def phone_info(self):
        super().phone_info()  # Call base method
        print(f"Cooling System: {self.cooling_system}")

    # Additional method specific to GamingPhone
    def boost_performance(self):
        if self.is_on:
            print(f"{self.brand} {self.model} is boosting performance for gaming!")
        else:
            print("Turn the phone ON first!")

# Creating objects
phone1 = Smartphone("Samsung", "Galaxy S23", 128, 4000)
phone2 = GamingPhone("Asus", "ROG Phone 7", 256, 6000, "Vapor Chamber Cooling")

# Using the objects
phone1.power_on()
phone1.phone_info()
print("\n")
phone2.power_on()
phone2.phone_info()
phone2.boost_performance()