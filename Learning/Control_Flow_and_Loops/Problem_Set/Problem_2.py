# check the input alphabet is vowel or consonant
al = input("Enter an alphabet :: ")
l = len(al)
# if l == 1:
#     if al=='a' or al=='e' or al=='i' or al=='o' or al=='u':
#         print("The alphabet is vowel")
#     elif al=='A' or al=='E' or al=='I' or al=='O' or al=='U':
#         print("The alphabet is vowel")
#     else:
#         print("The alphabet is consonant")
# else:
#     print("This is not a alphabat")

if l == 1:
    if al.lower() in 'aeiou':
        print("The alphabet is vowel")
    elif al.lower() in 'bcdfghjklmnpqrstvwxyz':
        print("The alphabet is consonant")
    else:
        print("This not a alphabet")
else:
    print("This not a alphabet")
