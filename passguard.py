
import getpass
import math
import re
from pathlib import Path


# Load common passwords and words
def load_common_passwords():
    file_path = Path(__file__).with_name("common.txt")

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return {
                line.strip().lower()
                for line in file
                if line.strip()
            }
    except FileNotFoundError:
        return set()


# Week 1: Character checks
def check_length(pw):
    return len(pw) >= 12


def check_lowercase(pw):
    return any(c.islower() for c in pw)


def check_uppercase(pw):
    return any(c.isupper() for c in pw)


def check_digits(pw):
    return any(c.isdigit() for c in pw)


def check_symbols(pw):
    return any(not c.isalnum() and not c.isspace() for c in pw)


# Week 2: Entropy calculation
def calculate_entropy(pw):
    pool_size = 0

    if check_lowercase(pw):
        pool_size += 26

    if check_uppercase(pw):
        pool_size += 26

    if check_digits(pw):
        pool_size += 10

    if check_symbols(pw):
        pool_size += 32

    if pool_size == 0:
        return 0

    entropy = len(pw) * math.log2(pool_size)
    return round(entropy, 2)


# Detect common passwords and words
def is_common_password(pw):
    common_passwords = load_common_passwords()
    pw_lower = pw.lower()

    return any(
        common in pw_lower
        for common in common_passwords
    )


# Detect keyboard and number sequences
def has_keyboard_sequence(pw):
    sequences = [
        "qwerty", "asdf", "zxcv",
        "1234", "2345", "3456",
        "4567", "5678", "6789",
        "9876", "8765", "7654",
        "abcd", "bcde", "cdef"
    ]

    pw_lower = pw.lower()

    return any(
        sequence in pw_lower
        for sequence in sequences
    )


# Detect repeated characters
def has_repeated_characters(pw):
    return re.search(r"(.)\1{2,}", pw) is not None


# Detect years between 1900 and 2099
def has_year_pattern(pw):
    return re.search(r"(19|20)\d{2}", pw) is not None


# Count all detected patterns
def get_pattern_warnings(pw):
    warnings = []

    if is_common_password(pw):
        warnings.append("Contains a common password or word.")

    if has_keyboard_sequence(pw):
        warnings.append("Contains a predictable sequence.")

    if has_repeated_characters(pw):
        warnings.append("Contains repeated characters.")

    if has_year_pattern(pw):
        warnings.append("Contains a year pattern.")

    return warnings


# Calculate final score
def calculate_score(pw):
    score = sum([
        check_length(pw),
        check_lowercase(pw),
        check_uppercase(pw),
        check_digits(pw),
        check_symbols(pw)
    ])

    warnings = get_pattern_warnings(pw)
    score = max(0, score - len(warnings))

    return score


def get_strength(score):
    if score <= 2:
        return "Weak"
    elif score <= 4:
        return "Medium"
    else:
        return "Strong"


# Suggestions
def get_tips(pw):
    tips = []

    if not check_length(pw):
        tips.append("Use at least 12 characters.")

    if not check_lowercase(pw):
        tips.append("Add lowercase letters.")

    if not check_uppercase(pw):
        tips.append("Add uppercase letters.")

    if not check_digits(pw):
        tips.append("Add at least one number.")

    if not check_symbols(pw):
        tips.append("Add at least one special symbol.")

    return tips


# Main program
if __name__ == "__main__":

    password = getpass.getpass("Enter a sample password: ")

    score = calculate_score(password)
    strength = get_strength(score)
    entropy = calculate_entropy(password)
    tips = get_tips(password)
    warnings = get_pattern_warnings(password)

    print("\nPassword Strength:", strength)
    print("Score:", score, "/ 5")
    print("Estimated Entropy:", entropy, "bits")

    if warnings:
        print("\nSecurity Warnings:")
        for warning in warnings:
            print("-", warning)

    if tips:
        print("\nSuggestions:")
        for tip in tips:
            print("-", tip)

    if not warnings and not tips:
        print("\nNo predictable patterns detected.")
