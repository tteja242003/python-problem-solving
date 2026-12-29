"""
Problem 2: Driving License Eligibility
Write a program to check driving license eligibility.

Conditions:
1. Ask the user's age.
2. If age is 18 or above:
   - Ask whether the user has passed the driving test.
   - If passed, print Eligible for license.
   - Otherwise, print Please pass the driving test.
3. If age is below 18, print Not eligible for license.
"""

age = int(input("enter user age : "))

if age >= 18 :
    
    test_passed = input("did you pass the driving test (type : yes/no ): ").lower()
    if test_passed == "yes":
        print("Eligible for license")
    else:
        print("Please pass the driving test")
else:
    print("Not eligible for license")