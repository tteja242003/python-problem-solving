"""
Write a Python program using a while loop 
to count how many times a particular digit appears in a number.
"""

d = 12342623
digit_to_count = 2

cnt = 0

while d > 0:
    last_digit = d % 10
    if last_digit == digit_to_count:
        cnt = cnt+1
    d = d//10
print(cnt)