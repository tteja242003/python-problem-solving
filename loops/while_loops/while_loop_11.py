"""
Check whether a number is prime
"""

number = int(input("enter a number : "))

d = 2
while d <= (number//2):
    if number%d==0:
        print("Not Prime")
        break
    d = d+1
else:
    print("Prime")
