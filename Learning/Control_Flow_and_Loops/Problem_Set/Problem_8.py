# Write a program to print multiplication table of a given number using for loop. using while loop
n = int(input("Enter a number :: "))
print(f"The multiplication table of {n} is :: ")
i = 1
while(i<=10):
    print(f"{n} * {i} = {n*i}")
    i+=1
