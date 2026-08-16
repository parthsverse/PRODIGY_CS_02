# Password Strength Checker

A simple Python-based Password Strength Checker that evaluates a password using common security criteria and gives users feedback for improvement.

## Internship Project

**Task:** Build a tool that assesses the strength of a password based on length, uppercase and lowercase letters, numbers, and special characters.

## Objective

The objective of this project is to create a beginner-friendly cybersecurity tool that helps users understand whether a password meets basic password-security requirements.

## Features

- Checks password length
- Checks for uppercase letters
- Checks for lowercase letters
- Checks for numbers
- Checks for special characters
- Gives a score out of 5
- Classifies the password as:
  - Very Weak
  - Weak
  - Medium
  - Strong
  - Very Strong
- Provides specific suggestions for improving weak passwords

## Technologies Used

- Python 3
- Regular Expressions (`re`)
- Command-line interface

## How It Works

The program checks five criteria:

| Criterion | Requirement |
|---|---|
| Length | At least 8 characters |
| Uppercase | At least one A-Z |
| Lowercase | At least one a-z |
| Number | At least one 0-9 |
| Special Character | At least one symbol |

Each satisfied criterion adds 1 point.

### Strength Rating

| Score | Rating |
|---:|---|
| 0-1 | Very Weak |
| 2 | Weak |
| 3 | Medium |
| 4 | Strong |
| 5 | Very Strong |

## Installation

Make sure Python 3 is installed.

Clone the repository:

```bash
git clone https://github.com/YOUR-USERNAME/password-strength-checker.git
cd password-strength-checker
```

No external packages are required.

## Run the Program

```bash
python password_strength_checker.py
```

On Windows, you can also use:

```bash
py password_strength_checker.py
```

## Example

```text
=============================================
       PASSWORD STRENGTH CHECKER
=============================================
Enter your password: Hello123

Strength: Strong
Score: 4/5

Suggestions:
- Add at least one special character (e.g., !, @, #, $).
```

A password such as `Hello@123` satisfies all five criteria:

```text
Strength: Very Strong
Score: 5/5

Excellent! Your password meets all five criteria.
```

## Project Structure

```text
password-strength-checker/
│
├── password_strength_checker.py
├── README.md
├── requirements.txt
├── .gitignore
└── LICENSE
```

## Security Note

This project is an educational password-strength assessment tool. It does not store, transmit, or save passwords.

The checker uses basic rules and should not be treated as a complete measure of real-world password security. A production application should also consider password breach databases, common-password lists, password length/entropy, and secure password-handling practices.

## Future Enhancements

- Add a graphical user interface (GUI)
- Add a password generator
- Check against common passwords
- Add an entropy estimate
- Add a password visibility toggle
- Add unit tests
- Add a web interface

## Author

**Parth Singh**  
B.Tech CSE  
IILM University, Greater Noida

## License

This project is licensed under the MIT License.
