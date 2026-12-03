
# PassGuard 🔐

### Password Strength Checker in Python

PassGuard is a beginner-friendly Python command-line tool that checks password strength using basic security rules and provides suggestions to improve weak passwords.

## Features

- Checks password length (minimum 12 characters).
- Detects lowercase and uppercase letters.
- Checks for numbers and special symbols.
- Calculates a password strength score out of 5.
- Classifies passwords as Weak, Medium, or Strong.
- Provides suggestions to improve password strength.
- Uses `getpass` to hide password input while typing.

## Requirements

- Python 3
- No external libraries required.

## How to Run

1. Clone this repository.
2. Open the project folder in the terminal.
3. Run:

```bash
python passguard.py
```

## Ethical Use

## Ethical Use

Scanning or attacking systems that you do not own or do not have written permission to test is illegal.

This project is designed to run on your own machine for educational purposes only.

Never print, store, or share real passwords.

## Author

MD Saif

## Week 2 – Entropy and Common Password Detection

### New Features
- Estimates password entropy in bits.
- Detects common passwords and words.
- Identifies keyboard and number sequences.
- Detects repeated characters.
- Identifies year patterns (1900–2099).
- Reduces the password score when predictable patterns are detected.
- Includes automated tests using pytest.

### Testing
Run tests with:

```bash
python -m pytest -v