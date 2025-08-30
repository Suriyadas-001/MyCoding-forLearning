# Instance var vs Class var and object introspection

class myCom:
    Name = 'Unknown'    # This is called class attribute
    def __init__(self,Name):
        self.Name = Name    # This is called instance attribute

    def getSalary(self):
        return 20000
    

ob = myCom("Audi")  # This will print whenever instance attribute is present 
# else it print class attribute

print(f"Using class name :: {myCom.Name}")  # This will print though instance var is present
# Using class name it always print class var and if it is not present then it show an error

print(f"Using object :: {ob.Name}")


# object introspection

# object introspection is about getting information about an object at runtime.
print(dir(ob))

# output ::
# ['Name', '__class__', '__delattr__', '__dict__', '__dir__', '__doc__', '__eq__', 
# '__firstlineno__', '__format__', '__ge__', '__getattribute__', '__getstate__', 
# '__gt__', '__hash__', '__init__', '__init_subclass__', '__le__', '__lt__', 
# '__module__', '__ne__', '__new__', '__reduce__', '__reduce_ex__', '__repr__', 
# '__setattr__', '__sizeof__', '__static_attributes__', '__str__', '__subclasshook__', 
# '__weakref__', 'getSalary']
