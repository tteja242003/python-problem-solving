"""
write a python program that checks given string is a
palindrome or not
"""

char = input("enter a string : ")

if char == char[::-1]:
    print("palindrome")
else:
    print("not a palindrome")