from getpass import getpass

COMMON_PASSWORDS = {
    "123456", "123456789", "12345678", "111111", "password", "password1",
    "password123", "passw0rd", "qwerty", "qwerty123", "abc123", "letmein",
    "welcome", "welcome1", "admin", "login", "iloveyou", "sunshine",
    "monkey", "dragon", "football", "princess", "1q2w3e4r",
}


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


def is_common_password(password):
    return password.lower() in COMMON_PASSWORDS


def evaluate_password(password):
    score = 0
    tips = []

    if is_common_password(password):
        tips.append("This is a very common password. Choose something unique.")
        return 0, tips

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


def main():
    print("Password Strength Checker")
    print("Press Enter on an empty line to quit.\n")

    while True:
        password = getpass("Enter a password: ")

        if password == "":
            print("Goodbye!")
            break

        score, tips = evaluate_password(password)
        print("Rating:", get_rating(score), "(" + str(score) + "/5)")
        for tip in tips:
            print("   -", tip)
        print()


if __name__ == "__main__":
    main()