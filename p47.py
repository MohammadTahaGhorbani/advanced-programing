class Vehicle:
    def __init__(self, make, model, year, color):
        self.make = make
        self.model = model
        self.year = year
        self.color = color
    def move(self):
        print("Vehicle is moving")

class HybridCar(Vehicle):
    def __init__(self, make, model, year, color, battery_kwh, tank_capacity):
        super().__init__(make, model, year, color)
        self.battery_kwh = battery_kwh
        self.tank_capacity = tank_capacity
        self.charge_level = 0
        self.fuel_level = 0
    def charge(self, amount):
        if amount > 0:
            self.charge_level = min(self.battery_kwh, self.charge_level + amount)
    def refuel(self, amount):
        if amount > 0:
            self.fuel_level = min(self.tank_capacity, self.fuel_level + amount)
    def move(self):
        if self.charge_level > 0:
            self.charge_level -= 1
            print("Harekat ba motor barghi")
        elif self.fuel_level > 0:
            self.fuel_level -= 1
            print("Harekat ba motor benzini")
        else:
            print("Enerzhi khodro tamoom shode ast")

car = HybridCar("Iran Khodro", "Samand", 1402, "Sefid", 8, 40)
car.charge(5)
car.refuel(20)
car.move()
car.move()
car.move()
print("Model:", car.model)
print("Battery:", car.charge_level)
print("Fuel:", car.fuel_level)
