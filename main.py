def check_length(password):
    return len(password) >= 8


def has_lowercase(password):
    return any(char.islower() for char in password)


def has_uppercase(password):
    return any(char.isupper() for char in password)


def has_digit(password):
    return any(char.isdigit() for char in password)


def has_symbol(password):
    return any(not char.isalnum() for char in password)


def evaluate_password(password):
    score = 0
    tips = []

    if check_length(password):
        score += 1
    else:
        tips.append("Use at least 8 characters.")

    if has_lowercase(password):
        score += 1
    else:
        tips.append("Add a lowercase letter.")

    if has_uppercase(password):
        score += 1
    else:
        tips.append("Add an uppercase letter.")

    if has_digit(password):
        score += 1
    else:
        tips.append("Add a number.")

    if has_symbol(password):
        score += 1
    else:
        tips.append("Add a symbol such as ! or @.")

    return score, tips


def get_rating(score):
    if score <= 2:
        return "Weak"
    elif score <= 4:
        return "Medium"
    else:
        return "Strong"


test_passwords = ["abc", "password", "Password1", "MyLongerPassword123!"]

for password in test_passwords:
    score, tips = evaluate_password(password)
    print(password, "->", get_rating(score), "(" + str(score) + "/5)")
    for tip in tips:
        print("   -", tip)