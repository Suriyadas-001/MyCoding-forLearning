# Write a program to print the following star pattern.
#   *
#  ***
# ***** for n = 3


n = int(input("Enter the value of n :: "))
for i in range(1, n+1):
    # print spaces
    for j in range(1, n-i+1):
        print(" ", end="")
    # print stars
    for k in range(1, 2*i):
        print("*", end="")
    print()
    
