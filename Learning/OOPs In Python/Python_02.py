# Constructor in Python
class MyCompany:

    # def __init__(self):       # It is call constructor
    #     Name = "QuantumCode"
    #     print(Name)


    def __init__(self,Name):    # it is a constructor
        self.Name = Name    # Instance variable
    def getName(self):
        return self.Name
    
class MyInfo:
    def __init__(self,name="unknown", age=0):   # we can set defualt value in constructor
        self.Name = name
        self.Age = age
    def disInfo(self):
        print(f"Your name is {self.Name} and age is {self.Age}")
    

# when object is created the constructor is automatically called
# ob1 = MyCompany() # Output : QuantumCode 

ob2 = MyCompany("Tesla")
print(ob2.getName()) # Output : Tesla


print("This is my info class :: ")
info1 = MyInfo("Suriya",)
info2 = MyInfo("Suriya",19)
info1.disInfo()
info2.disInfo()
