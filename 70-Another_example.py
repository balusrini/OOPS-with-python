# Method Overloading

class Area:
    
    def find_area(self, a=None , b=None):
        if(a!=None and b!=None):
            print("Area of Rectangle :", a * b)
        elif(a!=None):
            print("Area of Square :", a * a)
        else:
            print("Not Finding Area")
            
obj = Area()
obj.find_area()  
obj.find_area(2) 
obj.find_area(2,3)




print()
# Method Overiding  
class A:
    
    def showdata(self):
        print("I am in A")
        
class B(A):
    
    def showdata(self):
        print("i am in B") 
    
    
object = B()
object.showdata()   