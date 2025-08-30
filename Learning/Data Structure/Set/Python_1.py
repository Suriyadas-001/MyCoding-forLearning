set_1 = {"apple","banana","cherry"}
print(type(set_1))
print(set_1)
for i in set_1:
    print(i)

set_2 = {"Sujoy",True,85,75.34} # a set can contain various type of data
print(type(set_2))

set_3 = {} # this is empty dictionary
print(type(set_3)) 
set_4 = set() # this is empty set
print(type(set_4))
tuple_1 = () # empty tuple
print(type(tuple_1))

set_5 = {54} # this is set contain with only one element
print(type(set_5))

# print(set_5[0]) # we can not access set element like this 
myList = list(set_5)
print(myList[0])
print(myList)
print(set_5)

# sets are unordered
set_7 = {623,896,5623}
print(set_7)
set_7 = {53,76,56}
print(set_7)
for i in set_7:
    print(i)

set_8 = {34,67,1,4,5,2,9,1} # set can not contain duplicate value
# set method 
set_8.add(65)
print(set_8)
# set_8.remove(4) # it through an error if there are no element in the existing set
# set_8.add(1) # it contain only one '1' and as there are an element '1' it does through any error
# set_8.discard(5) # it remove an element but not through any element if not found
# set_8.pop()
l = len(set_8)
print("Length of the set is ",l)
print(set_8)

# set operations
a = {1,2,3}
b = {3,4,5}
c = {2,5,6}
print(a.union(b))
print(a.union(b).union(c))
print(a.intersection(b))
print(a.difference(b))

