"""
Problem 1: Login System
Create a simple login system.
- Ask the user to enter a username.
- If the username is correct (admin), ask for the password.
- If the password is correct (12345), print Login successful.
- Otherwise, print Incorrect password.
- If the username is incorrect, print Invalid username.
"""

username = input("enter username  :  ")

if username == "admin":
    
    password = input("enter password : ")

    if password == "12345":
        print("Login Successful")
    else:
        print("Incorrect Password")
else:
    print("Invalid Username")