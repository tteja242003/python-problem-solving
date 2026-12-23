"""
write a python program that checks a given year is a leap year
"""
"""
general solution:
year should be divisible by 400 or ,
year should be divisible by 4 but not divisible by 100
"""
year = int(input("enter a year : "))

if (year%400 == 0) or (year%4==0 and year%100!=0):
    print("yes leap year")
else:
    print("not a leap year")