"""
write a python program that checks if a given character 
is a vowel or a consonant.
"""
char = input("enter a character : ")

if char.isalpha() :
    if char in "AEIOUaeiou":
        print("Vowel")
    else:
        print("Consonant")
        
    