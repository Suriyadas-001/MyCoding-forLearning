tup_1 = (10,20,30) # tuple with more than one element
print(type(tup_1))
print(tup_1)
tup_1 = (40,50) # we can not modify but we can overwrite an existing tuple. Tuples are immutable.
print(tup_1)

tup_2 = () # empty tuple
print(type(tup_2))

tup_3 = (3) # this is not a tuple
print(type(tup_3))

tup_4 = (4,) # tuple contain with only one element
print(type(tup_4))

tup_5 = ("Suriya",True,65,53.86) # tuple contain with various type of data
print(type(tup_5))
for i in tup_5:
    print(f"element : {i} type {type(i)}")

# common tuple method
print(tup_5.count(65))
print(tup_5.index("Suriya"))
a,b,c,d = tup_5 # tuple unpacking
print(a)
print(b)
print(c)
print(d)

# slicing in tuple
print(tup_5)
print(tup_5[0:2])

