# check if the input string is 
# alphabet only
# digit only
# alphanumeric only

text = input("Enter any type of string :: ")
if text.isalpha():
    print("The string is only alphabet")
elif text.isdigit():
    print("The string is only digit")
elif text.isalnum():
    print("The string is alphanumeric")
elif text.isspace():
    print("The string is only spaces")
