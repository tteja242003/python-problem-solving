"""
Problem 3: College Admission
Write a program to check college admission eligibility.

Conditions:
- Ask the student's 12th percentage.
- If percentage is 60 or above:
  - Ask whether the student passed the entrance exam (yes or no).
  - If yes, print Admission confirmed.
  - Otherwise, print Entrance exam not qualified.
- If percentage is below 60, print Not eligible for admission.
"""

student_12th_percentage = int(input("enter students 12th percentage : "))

if student_12th_percentage>=60 and student_12th_percentage<=100:
    entrance_exam = input("did student passed the " \
    "entrance exam or not  type(yes/no) : ").lower()
    if entrance_exam == "yes":
        print("Admission confirmed")
    else:
        print("Entrance exam not qualified")
else:
    print("Not eligible for admission")