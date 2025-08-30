# Inheritance in Python

class Animal:
    def __init__(self,name):
        self.Name = name
    def speak(self):
        print("Generic animal sound ")
    
class Dog(Animal):
    def speak(self):
        print("Woof")

class Cat(Animal):
    def speak(self):
        print("Meow")


class Tiger(Animal):
    def Charecteristic(self):
        print("It kill other animal")

# creating object
myDog = Dog('Squizer')
myCat = Cat('Fluffy')
myTiger = Tiger('Royal Bengal Tiger')

# Display the name of Animal 
print(myDog.Name)
print(myCat.Name)
print(myTiger.Name)

# method of each child class
myDog.speak()
myCat.speak()
myTiger.speak()
myTiger.Charecteristic()