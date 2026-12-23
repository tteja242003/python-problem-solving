"""
question :
- write a python program that checks if a number is 
multiple of both 3 and 5
"""

number = int(input("enter a number : "))

if (number%3==0) and (number%5==0):
    print("yes the number is multiple of both 3 and 5")

if (number%3!=0) or (number%5!=0):
    print("no the number is not multiple of both 3 and 5")