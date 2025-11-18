import re

def validate_email(email):
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return re.match(pattern, email) is not None

def validate_password(password):
    # At least 8 chars, one uppercase, one lowercase, one digit, one special char
    pattern = r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&])[A-Za-z\d@$!%*?&]{8,}$'
    return re.match(pattern, password) is not None

email = input("Enter your email: ")
password = input("Enter your password: ")

if validate_email(email):
    print("Valid email.")
else:
    print("Invalid email.")

if validate_password(password):
    print("Valid password.")
else:
    print("Invalid password. Password must be at least 8 characters long, include uppercase, lowercase, digit, and special character.")