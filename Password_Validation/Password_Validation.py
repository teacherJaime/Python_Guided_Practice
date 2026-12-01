# This program validates a password based on the following criteria:
# 1. 8 characters long.
# 2. One uppercase letter.
# 3. One lowercase letter.
# 4. One digit.


def enter_password():
    return input("Enter password: ")

while True:
    password = enter_password()

    has_upper = any(char.isupper() for char in password)
    has_lower = any(char.islower() for char in password)
    has_digit = any(char.isdigit() for char in password)

    if len(password) < 8:
        print("ERROR: Password must be at least 8 characters long.")
    elif not has_upper:
        print("ERROR: Password must contain at least one uppercase letter.")
    elif not has_lower:
        print("ERROR: Password must contain at least one lowercase letter.")
    elif not has_digit:
        print("ERROR: Password must contain at least one digit.")
    else:
        print("Password accepted.")
        break