"""
question :
write python program that determines is a given number is 
a perfect square
"""

import math

number = int(input("enter a number : "))

square_root = round(math.sqrt(number))
print(square_root)

if (square_root*square_root) == number :
    print("perfect square")
if (square_root*square_root) != number :
    print("not a perfect square")
