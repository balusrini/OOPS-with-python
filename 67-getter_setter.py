'''
Getter ka kaam hota hai private variable ka value read karna
Getter methods data ko read-only access dete hain.

Setter ka kaam hota hai private variable ka value change/update karna.
Setter methods data ko write/update access dete hain.

'''

# class Student:
    
#     def __init__(self):
#         self.__name = ""  # private variable
        
#     def getname(self):
#         return self.__name
    
#     def setname(self, name):
#         self.__name= name
        
# obj = Student()
# obj.setname("Xeeshan")
# name = obj.getname()
# print(name)






class Student:
    def __init__(self, name, roll):
        self.name = name          # Public variable
        self._roll = roll         # Protected variable
        self.__marks = 0          # Private variable

    # Getter for private variable
    def get_marks(self):
        return self.__marks

    # Setter for private variable
    def set_marks(self, marks):
        if marks >= 0 and marks <= 100:
            self.__marks = marks
        else:
            print("Invalid Marks! 0-100 allowed.")

# ------------------------------
# Create object
s1 = Student("Ali", 101)

# Public → Direct Access
print(s1.name)    # ✅ Allowed
s1.name = "Ahmed" # ✅ Allowed
print(s1.name)


# Protected → Technically accessible, but not recommended outside class
print(s1._roll)   # ⚠ By convention, don't access outside class


# Private → ❌ Direct Access Not Allowed
# print(s1.__marks)  # ❌ AttributeError


# Access private variable via Getter & Setter
s1.set_marks(95)        # ✅ Safe update
print(s1.get_marks())   # ✅ Safe read


# Name Mangling (Not recommended, but possible)
print(s1._Student__marks)  # ⚠ Internally accessible
