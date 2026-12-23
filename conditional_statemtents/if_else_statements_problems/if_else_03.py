"""
write a python program that checks given number is prime 
"""

number = int(input("enter a number : "))
for i in range(2,(number//2)+1):
    if number%i==0:
        print("not a prime number")
        break
else:
    print("prime number")