myDic = {
    'keys' : 'values',
    'English' : 'Bengali',
    'I' : 'Ami',
    'You' : 'Tumi',
    'We' : 'Amra',
    'They' : 'Tara',
    'Our' : 'Amader'
}
print(type(myDic))
print(myDic)

print(f"Meaning of I, {myDic['I']}")
# we can change the value of this key
# access the value
val = myDic['You']
print(val)

# modify the value
myDic['You'] = 'Apni'
print(f"Now the new meaning of 'You' is {myDic['You']}")

Dic_1 = {} # empty dictionary
print(type(Dic_1)) 
# dictionary with one element
Dic_1 = {
    "Name" : "Suriya Das"
} # we can reassign dictionary
print(type(Dic_1))

# common dictionary metho
# print(myDic)
# for item in myDic:
#     print(item) # it only print keys of dictionary

print(myDic.keys())
print(myDic.values())
# print(myDic.items())
# myDic.pop('I')
print(myDic)
myDic.clear() # clear the dictionary
print(myDic)