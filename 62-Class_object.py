class Myclass:
    a = 10                # class variable
    
    def sumvalue(self):   # instance method (self zaroori)
        print(10 + 40)
    
    
# Object 1
My_object = Myclass()
print(My_object.a)  

# Object 2
My_object2 = Myclass()
print(My_object2.a)  

My_object.sumvalue()
