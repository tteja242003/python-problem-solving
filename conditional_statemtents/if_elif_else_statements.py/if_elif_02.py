"""
Problem 2: Even or Odd with Range
Take an integer from the user.
- If the number is greater than 0 and divisible by 2, print Even.
- If the number is greater than 0 and not divisible by 2, print Odd.
- If the number is 0, print Zero.
- Otherwise, print Negative number.
"""

number = int(input("enter a number : "))

if number>0 and number%2==0:
    print("Even")
elif number>0 and number%2!=0:
    print("Odd")
elif number==0:
    print("Zero")
else:
    print("Negative")