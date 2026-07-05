"""
=========================================================
SecurePass Pro
Module : strength.py

Description:
Checks the strength of generated passwords.

Author : Garvit Bansal
=========================================================
"""

import math
import string


def calculate_entropy(password):
    """
    Calculates password entropy.
    """

    pool = 0

    if any(c.islower() for c in password):
        pool += 26

    if any(c.isupper() for c in password):
        pool += 26

    if any(c.isdigit() for c in password):
        pool += 10

    if any(c in string.punctuation for c in password):
        pool += len(string.punctuation)

    if pool == 0:
        return 0

    entropy = len(password) * math.log2(pool)

    return round(entropy, 2)


def check_strength(password):
    """
    Returns password strength.
    """

    score = 0

    if len(password) >= 8:
        score += 1

    if len(password) >= 12:
        score += 1

    if any(c.islower() for c in password):
        score += 1

    if any(c.isupper() for c in password):
        score += 1

    if any(c.isdigit() for c in password):
        score += 1

    if any(c in string.punctuation for c in password):
        score += 1

    if score <= 2:
        return "🔴 Very Weak"

    elif score == 3:
        return "🟠 Weak"

    elif score == 4:
        return "🟡 Medium"

    elif score == 5:
        return "🟢 Strong"

    else:
        return "🟢 Very Strong"


def display_report(password):
    """
    Displays a complete security report.
    """

    print("\n" + "=" * 45)
    print("        PASSWORD SECURITY REPORT")
    print("=" * 45)

    print(f"Password           : {password}")
    print(f"Length             : {len(password)}")
    print(f"Strength           : {check_strength(password)}")
    print(f"Entropy            : {calculate_entropy(password)} bits")

    print("\nCharacter Analysis")
    print("-" * 45)

    print(f"Uppercase Letters  : {'Yes' if any(c.isupper() for c in password) else 'No'}")
    print(f"Lowercase Letters  : {'Yes' if any(c.islower() for c in password) else 'No'}")
    print(f"Digits             : {'Yes' if any(c.isdigit() for c in password) else 'No'}")
    print(f"Special Characters : {'Yes' if any(c in string.punctuation for c in password) else 'No'}")

    print("=" * 45)


# Testing
if __name__ == "__main__":

    pwd = input("Enter Password: ")

    display_report(pwd)