"""
Calculate factorial of a number
"""

n = int(input("enter n value : "))

fact = 1
while n>0:
    fact=fact*n
    n=n-1

print(f"factorial is  {fact}")
