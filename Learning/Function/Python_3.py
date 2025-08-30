# lamda function

# lamda functions are anonymous, inline functions

square = lambda x: x*x
print(square(4))

sum = lambda a,b: a+b
print(f"The sum of 6 and 4 is {sum(6,4)}")

greet = lambda : print("Good morning sir......")
greet()

num = 7
isEven = lambda: "Even" if num % 2 == 0 else "Odd"

print(isEven())
