import re

def check_password_strength(password):
    """Check password strength using five basic security criteria."""
    score = 0
    feedback = []

    # 1. Length
    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Use at least 8 characters.")

    # 2. Uppercase
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add at least one uppercase letter (A-Z).")

    # 3. Lowercase
    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add at least one lowercase letter (a-z).")

    # 4. Number
    if re.search(r"\d", password):
        score += 1
    else:
        feedback.append("Add at least one number (0-9).")

    # 5. Special character
    if re.search(r"[^A-Za-z0-9\s]", password):
        score += 1
    else:
        feedback.append("Add at least one special character (e.g., !, @, #, $).")

    if score == 5:
        strength = "Very Strong"
    elif score == 4:
        strength = "Strong"
    elif score == 3:
        strength = "Medium"
    elif score == 2:
        strength = "Weak"
    else:
        strength = "Very Weak"

    return strength, score, feedback


def main():
    print("=" * 45)
    print("       PASSWORD STRENGTH CHECKER")
    print("=" * 45)

    password = input("Enter your password: ")

    strength, score, feedback = check_password_strength(password)

    print(f"\nStrength: {strength}")
    print(f"Score: {score}/5")

    if feedback:
        print("\nSuggestions:")
        for suggestion in feedback:
            print(f"- {suggestion}")
    else:
        print("\nExcellent! Your password meets all five criteria.")


if __name__ == "__main__":
    main()
