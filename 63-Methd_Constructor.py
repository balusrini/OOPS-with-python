'''

Agr apny function mein variable use krna hy too
pehly apko premission leni prti hy self se ni to woh error dega


argument wali value ki self se premission nii lety woh useable hoti hy


conctructor begair call k print ho jata hy 
method mein object ko call krna prta hy 

'''

# use of self
class MY_class:
    a = 10
    
    # constructor
    def __init__(self):
        print("Wellcome Xeeshan")
        
    def show_value(self):
        self.c = self.a * self.a
        print(self.c)
        
    # method
    def show(self,a,b):
        print("Hi Xeeshan Fareed is Here...")
        print(a + b)
        
        
        
obj = MY_class()
obj.show_value()
obj.show(20,20)