"""
Print all prime numbers between 1 and 100
"""

def is_prime(number):
    d = 2
    while d <= (number//2):
        if number % d == 0 :
            return False
        d = d+1
    else:
        return True

i = 1
while i<=100:
    res = is_prime(i)
    if res == True:
        print(i)
    i = i+1


