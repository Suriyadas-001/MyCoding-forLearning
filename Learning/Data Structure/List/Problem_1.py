# Wap to store three fruits in a list entered by the user
# Algorithm 
# 1. first define a empty list
# 2. take input from user within a loop
# 3. print the list

fruits = []
print("Enter fruits name :: ")
for i in range(0,3):
    fruit = input(f"Fruit {i} :: ")
    fruits.append(fruit)

for f in fruits:
    print(f)