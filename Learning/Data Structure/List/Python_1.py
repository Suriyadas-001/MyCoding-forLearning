# list in python


myList = ["Suriya",76,5.98,True] # lists are mutable data type 
print(type(myList))
for i in myList:
    print(type(i))

myList_2 = [] # Empty list
print(type(myList_2))

# myList_3 = ["Suriya"] # list with one element
myList_3 = [4]
print(type(myList_3))

# exm_1 = [1,7,2,"Suriya","Abhi",True]
# exm_1.sort() // You can get error because there are various types of data in the list
# print(exm_1)

exm_2 = [5,1,9,34,87]
exm_2.sort()
print(exm_2)


# method of list data type in python

# exm_2.append(True)
# exm_2.pop()
exm_2.sort()
# exm_2.remove(5)
# exm_2.insert(3,76)
exm_2.reverse()
print(exm_2)

strList = ['B','A','J','D','I']
strList.sort()
print(strList)

# immutable nature of string 
# means that we can not modify a existing string but we can overwrite a new string 
# in a variable
myStr = "Suriya"
print(myStr)
var = myStr.replace('u','v')
print(f"After replace the new string is {var}")
myStr = "Sujoy"
print(myStr)
