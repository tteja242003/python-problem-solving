"""
question:
write a python program that determines if a number is 
perfect cube 
"""
number = int(input("enter a number : "))

cube_root = round(number ** (1/3))

if cube_root**3 == number :
    print("perfect cube")
if cube_root**3 != number :
    print("not a perfect cube")