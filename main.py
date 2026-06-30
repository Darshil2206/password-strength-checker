import re


def check_password(password):
    score = 0
    suggestions = []

    # Check password length
    if len(password) >= 8:
        score += 1
    else:
        suggestions.append("Use at least 8 characters.")

    # Check uppercase letter
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        suggestions.append("Add at least one uppercase letter.")

    # Check lowercase letter
    if re.search(r"[a-z]", password):
        score += 1
    else:
        suggestions.append("Add at least one lowercase letter.")

    # Check numbers
    if re.search(r"\d", password):
        score += 1
    else:
        suggestions.append("Include at least one number.")

    # Check special characters
    if re.search(r"[!@#$%^&*()_+\-=\[\]{};':\"\\|,.<>/?]", password):
        score += 1
    else:
        suggestions.append("Include at least one special character.")

    # Decide password strength
    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Medium"
    else:
        strength = "Strong"

    return strength, score, suggestions


def main():
    print("=" * 45)
    print("        PASSWORD STRENGTH CHECKER")
    print("=" * 45)

    while True:
        password = input("\nEnter a password: ")

        strength, score, suggestions = check_password(password)

        print("\nResult")
        print("-" * 45)
        print(f"Score    : {score}/5")
        print(f"Strength : {strength}")

        if suggestions:
            print("\nSuggestions:")
            for item in suggestions:
                print(f"- {item}")
        else:
            print("\nExcellent! Your password looks strong.")

        choice = input("\nCheck another password? (y/n): ").lower()

        if choice != "y":
            print("\nThanks for using Password Strength Checker!")
            break


if __name__ == "__main__":
    main()