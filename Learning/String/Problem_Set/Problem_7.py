# Write a program to print "Hello"
# centerd in a width of 20 with * padding
# left aligned with spaces (width 20)
# right aligned with - padding

orgStr = "Hello"
print(f"Original String :: {orgStr}")
print(orgStr.center(20,'*'))
print(orgStr.ljust(20))
print(orgStr.rjust(20,'-'))