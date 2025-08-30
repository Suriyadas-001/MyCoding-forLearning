# check a number is prime or not
num = int(input("Enter a number :: "))
con = True
if num>=2:
    for i in range(2,int(num/2+1)):
        if num%i == 0:
            con = False
            break
if con==True:
    print("It is prime number")
else:
    print("It is not a prime number")