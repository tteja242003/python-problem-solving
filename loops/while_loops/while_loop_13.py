"""
Reverse a string without using slicing
"""

string = input("enter a string : ")
i = len(string) - 1
output = ""

while i>=0 :
    ouput = ouput + string[i]
    i = i-1

print(output)