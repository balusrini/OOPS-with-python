'''
Data + Functions ko ek saath rakhna (class ke andar)

Data ko hide/protect karna (private/protected variables)

Access dena getter & setter ke through

'''

'''
Constructor me Private Method ko Call karke

class Student:
    def __init__(self, name):
        self.__name = name  # private variable
        self.__welcome()    # private method call

    def __welcome(self):
        print(f"Welcome {self.__name}!")

obj = Student("Ravi")  # Object banate hi private method chala

'''





class BankAccount:
    
    def __init__(self, owner, balance):
        self.owner = owner               # public
        self.__balance = balance         # private
        
    def bygetter(self):
        return self.__balance
    
    def bysetter(self, amount):
        if amount >= 0:
            self.__balance = amount
        else:
            print("Invalid amount!")
        
        
obj =BankAccount("Imran", 2200)

print(obj.bygetter())

obj.bysetter(54000)     # ✅ Safe update
print(obj.bygetter())  # Output: 54000


# Direct access ❌
# print(obj.__balance)    # AttributeError