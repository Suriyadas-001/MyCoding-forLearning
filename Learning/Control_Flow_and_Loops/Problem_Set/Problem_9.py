# Write a program to find whether a given number is prime or not.

num = int(input("Enter a number :: "))
con = True
if num<=1:
    con = False
else:
    for i in range(2,int(num/2)+1):
        if num%i == 0:
            con = False
            break

if con:
    print("The number is prime")
else:
    print("The number is not prime")
