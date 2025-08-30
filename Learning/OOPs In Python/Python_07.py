# Operator Overloading -- using magic method Process


class Point:
    def __init__(self,x,y): # set instance value
        self.x = x  # set the value of x
        self.y = y  # set the value of y
    
    def __add__(self,other):
        return Point(self.x+other.x,self.y+other.y)
    
    def __sub__(self,other):
        return Point(self.x-other.x,self.y-other.y)
    
    # def sum(self,Object_p):
    #     return Point((self.x+Object_p.x),self.y+Object_p.y) # return a instance of Point class
    
P1 = Point(1,4)
P2 = Point(4,7)
P3 = P1+P2      # This works like P3 = P1.sum(P2)
P4 = P1-P2

print(f"{P3.x},{P3.y}")
print(f"{P4.x},{P4.y}")