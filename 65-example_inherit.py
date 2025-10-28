# Example: Vehicle → Car

class vehicle:
    
    def __init__ (self, brand, speed):
        self.brand = brand
        self.speed = speed
        
    def start(self):
        print(f"{self.brand} is starting.......")
        
class car(vehicle):
    
    def __init__(self, brand, speed, color):
        super().__init__(brand, speed)
        self.color = color
        
    
    def show_details(self):
        print(f"Brand: {self.brand}, Speed: {self.speed}, Color: {self.color}")
        
        
obj = car("Toyota", 132, "red")
obj.start()
obj.show_details()