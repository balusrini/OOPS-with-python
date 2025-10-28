'''
Student Management System (Beginner)
Concepts used: Class, attributes, methods, constructor.

Example flow:
Student class → name, age, roll_no attributes.
Methods to display student info.
Ek list mein multiple students store karke unka data print karna.

'''

class Student:
    
    def __init__(self, name, age, roll_no):
        self.Name = name
        self.Age = age
        self.RollNo = roll_no
        
    def display_info(self):
        print(f"Name : {self.Name}, Age : {self.Age}, Roll_No : {self.RollNo}")
        
Student_list = []

for i in range(3):
    print(f"\nEnter details for Student {i+1}")
    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    roll_no = input("Enter Roll No: ")
    
    student_obj = Student(name, age, roll_no)
    Student_list.append(student_obj)
    
for student in Student_list:
    student.display_info()
    