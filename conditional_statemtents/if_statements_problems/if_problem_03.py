"""
question:
- write a python program that determines if a number is
positive, negative and zero . using only if statements and 
no elif or else
"""
number = int(input("enter a number : "))

if number>0:
    print("positive")

if number<0:
    print("negative")

if number == 0:
    print("zero")