import getpass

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


def calculate_score(pw):
    score = 0

    if check_length(pw):
     score += 1

    if check_lowercase(pw):
        score += 1

    if check_uppercase(pw):
        score += 1

    if check_digits(pw):
        score += 1

    if check_symbols(pw):
        score += 1

    return score



def get_strength(score):
    if score <= 2:
        return "Weak"
    elif score <= 4:
        return "Medium"
    else:
        return "Strong"

def get_tips(pw):
    tips = []

    if len(pw) < 12:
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

password = getpass.getpass("Enter your password: ")

score = calculate_score(password)
strength = get_strength(score)
tips = get_tips(password)

print("\nPassword Strength:", strength)
print("Score:", score, "/ 5")

if tips:
    print("\nSuggestions:")
    for tip in tips:
        print("-", tip)
else:
    print("Your password meets all the current checks!")