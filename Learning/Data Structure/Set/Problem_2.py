# Can we have a set with 18(int) and '18' (str) as a value in it?
myset = {18,'18'}

for item in myset:
    print(f"{item} : data type {type(item)}")