# Wap to accept marks of 6 students and display them in a sorted manner
marks = []
print("Enter marks for 6 student :: ")
for i in range(0,6):
    m = int(input(f"Enter marks for {i+1} student :: "))
    marks.append(m)

marks.sort()

print("The marks in sorted manner :: ")
for m in marks:
    print(m)
