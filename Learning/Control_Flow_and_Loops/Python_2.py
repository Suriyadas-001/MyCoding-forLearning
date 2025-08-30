# match-case

a = int(input("Enter first number :: "))
b = int(input("Enter second number :: "))

print("..........Operation..............")
print("1. Addition 2. Subtraction 3. Multiplication 4. Division")
ch = int(input("Enter your choice :: "))

match ch:
    case 1:
        res = a+b
    case 2:
        res = a-b
    case 3:
        res = a*b
    case 4:
        res = a/b
    case _:
        print("Your choice not in the list")

if(ch in (1,2,3,4)):
    print(f"The result is {res}")