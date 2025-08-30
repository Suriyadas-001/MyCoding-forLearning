# Create an empty dictionary. Allow 4 friends to enter their favorite language
# as value and use key as names. Assume that the names are unique.

lan = {} # this is an empty dictionary

for i in range(0,4):
    name = input("Enter your name :: ")
    lang = input("Enter language :: ")
    lan.update({name:lang})


print(lan.items())

# If the names of two firend are same then what will hapen?


# Enter your name :: S
# Enter language :: py
# Enter your name :: S
# Enter language :: java
# dict_items([('S', 'java')])