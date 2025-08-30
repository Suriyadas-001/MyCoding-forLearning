# Write a program using functions to find greatest of three numbers.


# def Greatest_among_three(a,b,c):
#     if a>b:
#         if a>c:
#             h = a
#         else:
#             h = c
#     else:
#         if b>c:
#             h = b
#         else:
#             h = c
#     return h

# print("The highest number is ",Greatest_among_three(-75,-4,-7))

def MaxValue(a,b,c):
    return max(a,b,c)

def MinValue(a,b,c):
    return min(a,b,c)


print("The highest number is ",MaxValue(-75,-4,-7))
print("The highest number is ",MinValue(-75,-4,-7))