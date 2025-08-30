# recursion in python
def rec(n):
    if n==0 or n==1:
        return 1
    else:
        return n*rec(n-1)

print(f"factorial of 5 is {rec(5)}")