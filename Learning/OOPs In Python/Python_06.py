# Operator Overloading -- Mannual Process


class Point:
    def __init__(self,x,y): # set instance value
        self.x = x  # set the value of x
        self.y = y  # set the value of y
    def sum(self,Object_p):
        return Point((self.x+Object_p.x),self.y+Object_p.y) # return a instance of Point class
    def Res(self):
        return (f"The point is ({self.x},{self.y})")    # display the value of a object
P1 = Point(9,5)
print(P1.Res())
P2 = Point(5,7)
print(P2.Res())

print("The final point is :: ",end="")
newP = P1.sum(P2)   # This method return a instance so that newP is a an onject now
print(newP.Res())