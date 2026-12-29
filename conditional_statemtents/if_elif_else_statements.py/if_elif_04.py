"""
Problem 4: Age Category
Take the age from the user.
- 0–12 → Child
- 13–19 → Teenager
- 20–35 → Young Adult
- 36–59 → Adult
- 60 and above → Senior Citizen
- Negative age → Invalid age
"""

age = int(input("enter age : "))

if age >= 60 :
    print("Senior Citizen")
elif age >=36 and age<=59:
    print("Adult")
elif age>=20 and age<=35:
    print("Young Adult")
elif age>=13 and age<=19:
    print("Teenager")
elif age>=0 and age<=12:
    print("Child")
else:
    print("Invalid Age")