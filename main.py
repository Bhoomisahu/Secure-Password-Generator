import re
import string
import secrets

def check_strength(password):
    score = 0

    if len(password) >= 12:
        score += 1

    if re.search(r"[A-Z]", password):
        score += 1

    if re.search(r"[a-z]", password):
        score += 1

    if re.search(r"[0-9]", password):
        score += 1

    if re.search(r"[^a-zA-Z0-9]",password):
        score += 1

    if score <= 2:
        return "Weak"
    elif score <= 4:
        return "Medium"
    else:
        return "Strong"


try:
    length = int(input("Enter password length:"))


    if length < 8 or length > 64:
        print("Password length must be between 8 and 64.")
        exit()

except ValueError:
    print("Please enter a valid number.")
    exit()

characters = ""
selected_groups = []

upper = input("Include uppercase letters? (y/n): ")
lower = input("Include lowercase letters? (y/n): ")
digits = input("Include numbers? (y/n): ")
symbols = input("Input special characters? (y/n): ")

if upper.lower() == "y":
    selected_groups.append(string.ascii_uppercase)

if lower.lower() == "y":
    selected_groups.append(string.ascii_lowercase)

if digits.lower() == "y":
    selected_groups.append(string.digits)

if symbols.lower() == "y":
    selected_groups.append(string.punctuation)

if not selected_groups:
    print("Select at least one character group.")

else:
    characters = "".join(selected_groups)
    password = []

    for group in selected_groups:
        password.append(secrets.choice(group))

    for i in range(length - len(password)):
        password.append(secrets.choice(characters))

    secrets.SystemRandom().shuffle(password)

    password = "".join(password)

    print("Generated password:", password)
    print("Password strength:", check_strength(password))