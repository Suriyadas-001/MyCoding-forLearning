# Wap to input eight numbers from the user and display all the unique numbers
print("Enter eight numbers :: ")
number = set() # define a empty set
for i in range(0,8):
    num = int(input(f"{i+1} number :: "))
    number.add(num)

print("The unique numbers are :: ")
for item in number:
    print(item)
