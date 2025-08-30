# Wap to create a dictionary of English words with values as their Bengali translation
# Provides user with an option to look it up!

myDic = {
    'keys' : 'values',
    'English' : 'Bengali',
    'I' : 'Ami',
    'You' : 'Tumi',
    'We' : 'Amra',
    'They' : 'Tara',
    'Our' : 'Amader'
}

ben = input("Enter English word :: ")
print("The Bengali word is ",myDic[ben])