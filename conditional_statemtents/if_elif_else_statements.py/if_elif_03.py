"""
Problem 3: Student Grade Calculator
Take marks from the user (0–100).
Marks	Grade
90–100	A
80–89	B
70–79	C
60–69	D
Below 60	Fail
Also, print Invalid marks if marks are below 0 or above 100.
"""
marks = int(input("enter student marks : "))

if marks>=90 and marks<=100:
    print("Grade A")
elif marks>=80 and marks<=89:
    print("Grade B")
elif marks>=70 and marks<=79:
    print("Grade C")
elif marks>=60 and marks<=69:
    print("Grade D")
elif marks>=0 and  marks<60:
    print("Fail")
else:
    print("Invalid Marks")