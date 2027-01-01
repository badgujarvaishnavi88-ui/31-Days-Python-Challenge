
# Day 07: Logical Operators in Python

age = 20
has_id = True

# AND Operator
print("AND:", age >= 18 and has_id)

# OR Operator
print("OR:", age >= 18 or has_id)

# NOT Operator
print("NOT:", not has_id)

# Practical Example: Login Validation
username = "Vaishnavi"
password = "python123"

is_username_valid = username == "Vaishnavi"
is_password_valid = password == "python123"

if is_username_valid and is_password_valid:
    print("Login Successful!")
else:
    print("Invalid Username or Password!")
