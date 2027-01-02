"""
Count vowels in a string
"""

string = input("enter a string : ")
cnt = 0
i = 0
while i <= len(string)-1 :

    if string[i] in "AEIOUaeiou":
        cnt = cnt + 1

    i = i+1

print(cnt)
