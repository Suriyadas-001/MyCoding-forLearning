# super() keyword in python
class Shape:
    var = 56
    def Meth1(self):
        print("I am Method 1 in Shape class ")

    def __init__(self):
        print("I am super class constructor ")
    
class Circle(Shape):
    def Meth2(self):
        super().Meth1()     # it call invoke super class method
        print(f"I am super class var = {super().var}")  # it can use super class var
    def __init__(self):
        super().__init__()  # it call super class constructor


ob_of_Cir = Circle()
ob_of_Cir.Meth2()