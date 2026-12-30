"""
Calculate sum of first N natural numbers
"""
N = int(input("enter a N values : "))

s = 0
while N>0:
    s=s+N
    N=N-1

print("sum of first N natural numbers : ",s)
