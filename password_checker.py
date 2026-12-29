
import getpass
import string

COMMON_PASSWORDS = [
    "password", "123456", "qwerty",
    "password123", "admin", "12345678"
]

def check_password(password):
    score = 0
    advice = []

    if len(password) >= 12:
        score += 1
    else:
        advice.append("Use at least 12 characters.")

    if any(c.islower() for c in password):
        score += 1
    else:
        advice.append("Add lowercase letters.")

    if any(c.isupper() for c in password):
        score += 1
    else:
        advice.append("Add uppercase letters.")

    if any(c.isdigit() for c in password):
        score += 1
    else:
        advice.append("Add numbers (digits).")

    if any(c in string.punctuation for c in password):
        score += 1
    else:
        advice.append("Add special characters.")

    if password.lower() not in COMMON_PASSWORDS:
        score += 1
    else:
        advice.append("Avoid common passwords.")

    if not any(password[i] == password[i+1] ==
               password[i+2] for i in range(len(password)-2)):
        score += 1
    else:
        advice.append("Avoid long runs of the same character.")

    if score <= 3:
        strength = "Weak"
    elif score <= 5:
        strength = "Medium"
    else:
        strength = "Strong"

    print("\nPassword Strength:", strength)
    print("Score:", score, "/ 7")

    if advice:
        print("\nHow to improve:")
        for tip in advice:
            print("-", tip)
    else:
        print("Great! Your password meets all checks.")

password = getpass.getpass("Enter your password: ")
check_password(password)
