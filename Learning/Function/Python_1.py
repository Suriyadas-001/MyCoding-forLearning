# defining function in python

def greet(name): # def keyword is used to define a function
    # this is function defenition
    print(f"Hello {name}, how are you ?") 

greet('Suriya')

# function argument and return value


def sum(a,b): # formal parameter
    return a+b # it return a value 
res = sum(1,2) # actual parameter
print(f"Sum of 1 and 2 is {res}") 


# default argument
def welcome(name="Sir"): # here "Sir" is defualt argument
    print(f"Hello {name}, Good morning.......")

welcome('Sujoy')
welcome("Abhi")
welcome() # it means if we do not pass a value by defualt its value is "Sir"


# keyword Argument

def student(name,age):
    print(f"The age of {name} is {age}")

student(age=19,name='Suriya')
student('Sujoy',18)