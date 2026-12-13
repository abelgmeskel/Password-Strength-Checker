# Password Strength Checker

A command-line tool written in Python that rates the strength of a password and tells the user how to improve it. Passwords are typed with hidden input and are never stored or sent anywhere.

## Features

- Checks password length (8 or more characters)
- Checks for lowercase letters, uppercase letters, digits, and symbols
- Scores each password from 0 to 5 and rates it Weak, Medium, or Strong
- Gives specific tips for every check that failed
- Rejects passwords found in a list of common passwords, whatever their score
- Hides typing with Python's `getpass` module

## How the Rating Works

| Score  | Rating |
| ------ | ------ |
| 0 to 2 | Weak   |
| 3 to 4 | Medium |
| 5      | Strong |

Each of the five checks (length, lowercase, uppercase, digit, symbol) adds one point. A password on the common-password list always scores 0.

## Requirements

- Python 3.9 or newer
- No external libraries (uses only the built-in `getpass` module)

## How to Run

1. Clone the repository:

   ```
   git clone https://github.com/abelgmeskel/Password-Strength-Checker.git
   cd Password-Strength-Checker
   ```

2. Run the program:

   ```
   python3 main.py
   ```

3. Type a password and press Enter. Nothing appears on screen while you type, which is intentional. Press Enter on an empty line to quit.

Use sample passwords when testing, not passwords you actually use.

## Project Structure

```
Password-Strength-Checker/
├── main.py        # Application code
├── README.md      # Project documentation
└── .gitignore     # Files Git should not track
```

## Limitations

- The common-password list is a short sample. Real tools check against lists of millions of leaked passwords.
- The tool does not detect patterns such as keyboard sequences (`qwertyuiop`) or dictionary words with small changes.
- A high score does not guarantee a password is safe, especially if it is reused across sites.

## What I Learned

- Writing small, single-purpose functions and combining them
- Using string methods and `any()` to inspect text
- Returning multiple values from a function
- Reading hidden input with `getpass`
- Why common passwords are weak even when they meet complexity rules

## Author

Abel Gebremeskel
