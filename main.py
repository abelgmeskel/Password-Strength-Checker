def check_length(password):
    return len(password) >= 8


test_passwords = ["abc", "password", "MyLongerPassword123"]

for password in test_passwords:
    if check_length(password):
        print(password, "-> length OK")
    else:
        print(password, "-> too short")