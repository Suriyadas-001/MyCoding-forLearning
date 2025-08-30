# classes and objects in python

class Phone:    # class declaration
    os_version = "Android_15"   # class attribute
    def Name(self): # Method(function inside the class) declaration
        print("Realme")

    # def Camera():
    #     print("50 mp")

Suriya = Phone()    # creating object
Sujoy = Phone()
# Suriya.Camera() # It show a error because Camera does not refer object
Sujoy.Name()

print("Instance variable :: ",Suriya.os_version)