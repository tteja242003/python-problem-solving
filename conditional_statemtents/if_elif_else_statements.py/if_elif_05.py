"""
Problem 5: Largest of Three Numbers
Take three numbers from the user and print the largest number using if-elif-else.
"""

number_1 = int(input("enter first number : "))
number_2 = int(input("enter second number : "))
number_3 = int(input("enter third number : "))

if number_1 > number_2 and number_1>number_3:
    print(f"{number_1} is the largest")

elif number_2>number_1 and number_2>number_3:
    print(f"{number_2} is the largest")
    
else:
    print(f"{number_3} is the largest")