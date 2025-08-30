# Taking user input
age = input("Enter your age :: ");

print("Your age is :: ",age)
print("\nBefore type casting ",type(age))

age = int(age)
print("Your age is :: ",age)
print("\nAfter type casting ",type(age))