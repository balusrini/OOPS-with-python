'''
Method Overloading
-> Naam same hoga
-> Parameters (number/type) alag honge
-> Inheritance use nahi hui → Overloading ka case.


Method Overriding
-> Naam same hoga
-> Parameters same ho sakte hain

''' 


# Method overiding

class Cat():
    def sound(self):
        print("Meow! Meow!")
            
class Dog(Cat):
    def sound(self):
        super().sound()
        print("Bark! Bark!")
       
        
obj = Dog()
obj.sound()





print()
# Different classes with the same method and parameters:
class Car:
    
    def __init__(self, brand, model):
        self.Brand = brand
        self.Model = model
        
    def move(self):
        print("Drive!")
    
class Boat:
    
    def __init__(self, brand, model):
        self.Brand = brand
        self.Model = model
        
    def move(self):
        print("Sail!")
        
class Plane:
    
    def __init__(self, brand, model):
        self.Brand = brand
        self.Model = model
        
    def move(self):
        print("Fly!")
        
        
car_obj = Car("Ford", "Mustang")       #Create a Car object
boat_obj = Boat("Ibiza", "Touring 20") #Create a Boat object
plane_obj = Plane("Boeing", "747")

for x in (car_obj, boat_obj, plane_obj):
    x.move()
    
    
    
  
  
print()  
# Method Overloading
 
class Fruit:
    def info(self, name=None, color=None):
        if name and color:
            print(f"{name} is {color}.")
        elif name:
            print(f"This fruit is {name}.")
        else:
            print("No fruit information provided.")

f = Fruit()

f.info()                    # No fruit information provided.
f.info("Apple")             # This fruit is Apple.
f.info("Banana", "Yellow")  # Banana is Yellow.
