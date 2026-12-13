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


test_passwords = ["abc", "password", "Password1", "MyLongerPassword123!"]

for password in test_passwords:
    print(password)
    print("  length 8+:", check_length(password))
    print("  lowercase:", has_lowercase(password))
    print("  uppercase:", has_uppercase(password))
    print("  digit:    ", has_digit(password))
    print("  symbol:   ", has_symbol(password))