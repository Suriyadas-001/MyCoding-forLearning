# Simple Guess Game Store a random number in a variable
# Keep asking the user to guess until they guess correctly.

import random as rd
l = 0
h = 20
ran_num = rd.randint(l,h)

n = int(input("Guess a number between 0 to 20 :: "))

if n>=0 and n<=20:
    while ran_num!=n:
        if ran_num>=n:
            l=n+1
        else:
            h=n-1
        n = int(input(f"Try again! between {l} to {h} :: "))
    print("Congratulation")
else:
    print("The number is not between 0 to 20")