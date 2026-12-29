
# Password Strength Checker

## About
This is a Python project that checks password strength and provides suggestions to improve password security.

## Features
- Checks password length (12 or more characters).
- Checks lowercase letters.
- Checks uppercase letters.
- Checks digits.
- Checks special characters.
- Detects common passwords.
- Detects repeated characters.
- Gives Weak, Medium, or Strong ratings.
- Uses getpass to hide password input.

## Scoring System
There are 7 checks. Each passed check gives 1 point.

- 0-3: Weak
- 4-5: Medium
- 6-7: Strong

## How to Run

1. Install Python 3.
2. Download this repository.
3. Open the folder in VS Code.
4. Run:

```bash
python password_checker.py
```

## Test Results

| Password | Result |
|---|---|
| password123 | Weak |
| 123456 | Weak |
| qwerty | Weak |
| Hello123 | Medium |
| MyPassword@123 | Strong |
| RainyDay#2026Cloud | Strong |

## Security
The password is not printed or saved to a file.
