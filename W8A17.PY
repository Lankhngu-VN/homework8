class Vehicle:
    def __init__(self, brand, speed):
        self.brand = brand
        self.speed = speed

    def info(self):
        return f"{self.brand}-{self.speed}"
    
class Car(Vehicle):
    def __init__(self, brand, speed, seats):
        super().__init__(brand, speed)
        self.seats =seats
    def info(self):
        return f"{super().info()}-{self.seats}"
    
loaixe = input()
params = input().split()
if loaixe == {"Vehicle"}:
    obj = Vehicle(params[0], params[1])
else:
    obj = Car(params[0], params[1], params[2])
print(obj.info())