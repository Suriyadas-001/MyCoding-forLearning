# scope of a variable


x = 1   # accessible everywhere so it is global variable
def my_func():
    y = 2   # accessible only within that function so it is local variable
    print(f"x = {x} and y = {y}")
my_func()
# print(f"x = {x} and y = {y}") // so it show an error


# global keyword

x = 10 # global variable
print(f"Before modify x = {x}")
def modify_global():
    global x,y
    x = 5 # modifies the global x
    y = 6

modify_global()
print(f"After modify x = {x}")
print(f"The value of y is {y}")
