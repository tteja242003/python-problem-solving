"""
Problem 4: Electricity Bill
Write a program to calculate an electricity bill.

Conditions:
1. Ask the number of units consumed.
2. If units are greater than or equal to zero:
   - If units are between 0 and 100, charge ₹2 per unit.
   - If units are between 101 and 200, charge ₹3 per unit.
   - If units are above 200, charge ₹5 per unit.
3. Otherwise, print Invalid units.
"""

units_consumed = int(input("enter how many units consumed : "))
total_amount = 0

if units_consumed>=0:
    if units_consumed>0 and units_consumed<=100:
        total_amount = units_consumed * 2
    elif units_consumed>100 and units_consumed<=200:
        total_amount = units_consumed * 3
    else:
        total_amount = units_consumed * 5

    print("total amount to pay : ",total_amount)
else:
    print("Invalid Units")