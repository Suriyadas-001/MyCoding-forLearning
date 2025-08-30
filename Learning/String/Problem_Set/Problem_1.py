# Write a python program to print the first, middle, and last charecter of the string
mystr = input("Enter a string :: ")
l = len(mystr)
print("first charecter of the string is {}".format(mystr[0]))
print("second charecter of the string is {}".format(mystr[int(l/2)]))
print("third charecter of the string is {}".format(mystr[l-1]))