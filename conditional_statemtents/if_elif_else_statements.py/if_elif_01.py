"""
Write a Python program that takes a number from the user and checks whether it is:
- Positive
- Negative
- Zero
"""

number = int(input("enter a number : "))

if number>0:
    print("Positive")
elif number<0:
    print("Negative")
else:
    print("Zero")