"""
Find the largest number in a list without max()
"""

x = [12,422,3,22,56,54,9]

largest = x[0]
i = 0

while i <= len(x)-1:
    if x[i] > largest:
        largest = x[i]
    i = i+1

print(largest)