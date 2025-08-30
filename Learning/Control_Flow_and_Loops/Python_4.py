# break, continue and pass statement
print("break statement :: ")
for i in range(0,5):
    if(i==3):
        break
    print(i)
    
print("continue statement :: ")
for i in range(0,10):
    if i==5:
        continue
    print(i)

print("pass statement :: ")
for i in range(0,10):
    if(i==3):
        pass