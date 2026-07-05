"""
=========================================================
SecurePass Pro
Module : generator.py

Description:
Generates strong and secure random passwords.

Author : Garvit Bansal
=========================================================
"""

import random
import string


# Character Sets
UPPERCASE = string.ascii_uppercase
LOWERCASE = string.ascii_lowercase
DIGITS = string.digits
SPECIAL = "!@#$%^&*()_+-=[]{}|;:,.<>?"

# Combined Character Pool
ALL_CHARACTERS = UPPERCASE + LOWERCASE + DIGITS + SPECIAL


def generate_password(length):
    """
    Generates a secure password.

    Parameters:
        length (int)

    Returns:
        str
    """

    if length < 4:
        raise ValueError("Password length must be at least 4.")

    # Mandatory Characters
    password = [
        random.choice(UPPERCASE),
        random.choice(LOWERCASE),
        random.choice(DIGITS),
        random.choice(SPECIAL)
    ]

    # Remaining Characters
    for _ in range(length - 4):
        password.append(random.choice(ALL_CHARACTERS))

    # Shuffle Password
    random.shuffle(password)

    return "".join(password)


def generate_multiple_passwords(count, length):
    """
    Generates multiple passwords.

    Parameters:
        count (int)
        length (int)

    Returns:
        list
    """

    passwords = []

    for _ in range(count):
        passwords.append(generate_password(length))

    return passwords


def password_statistics(password):
    """
    Returns statistics of a password.
    """

    stats = {
        "Length": len(password),
        "Uppercase": 0,
        "Lowercase": 0,
        "Digits": 0,
        "Special": 0
    }

    for char in password:

        if char in UPPERCASE:
            stats["Uppercase"] += 1

        elif char in LOWERCASE:
            stats["Lowercase"] += 1

        elif char in DIGITS:
            stats["Digits"] += 1

        elif char in SPECIAL:
            stats["Special"] += 1

    return stats


def display_statistics(password):
    """
    Prints password statistics.
    """

    stats = password_statistics(password)

    print("\nPassword Statistics")
    print("-" * 30)

    for key, value in stats.items():
        print(f"{key:<12}: {value}")


# Testing
if __name__ == "__main__":

    pwd = generate_password(16)

    print("\nGenerated Password")
    print(pwd)

    display_statistics(pwd)