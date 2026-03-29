# Challenge: Password Strength Checker

# Write a Python program that:

# Asks the user to enter a password
# Checks if the password is strong based on these rules:

# A strong password must:

# Be at least 8 characters long
# Contain at least:
# 1 lowercase letter
# 1 uppercase letter
# 1 digit
# 1 special character (e.g. !@#$%^&*)
# Output:
# If strong → "Strong password"
# If not → "Weak password"
# Example:
# Enter password: Hello123!
# Strong password
# Enter password: hello
# Weak password

import string

while True:
    password = input("Please enter a password: ")

    has_upper = False
    has_lower = False
    has_digit = False
    has_special = False

    for char in password:
        if char.isupper():
            has_upper = True
        elif char.islower():
            has_lower = True
        elif char.isdigit():
            has_digit = True
        elif char in string.punctuation:
            has_special = True

    if has_upper and has_lower and has_digit and has_special and len(password) >= 8:
        print("Password is strong asf")
    else:
        print("Password is weak asf")
        
    
        
