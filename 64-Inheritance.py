'''

Inheritance allows us to define a class that inherits all the methods and properties from another class.

Parent class is the class being inherited from, also called base class.

Child class is the class that inherits from another class, also called derived class.

'''


# Single Inheritance
class A:
    
    def displayA(self):
        print("Inheritance A Class")


class B(A): 
           
    def displayB(self):
        print("Inheritance B Class")
        
        
obj = B()
obj.displayA()
obj.displayB()




print()
# Multi Label Inheritance
class A:
    
    def displayA(self):
        print("Inheritance A Class")


class B(A): 
           
    def displayB(self):
        print("Inheritance B Class")
        
        
class C(B): 
           
    def displayC(self):
        print("Inheritance C Class")
        
        
obj = C()
obj.displayA()
obj.displayB()
obj.displayC()






print()
# Multiple Inheritance
class A:
    
    def displayA(self):
        print("Parent A Class")


class B: 
           
    def displayB(self):
        print("Parent B Class")
        
        
class C(A,B): 
           
    def displayC(self):
        print("Child C Class")
        
        
obj = C()
obj.displayA()
obj.displayB()
obj.displayC()