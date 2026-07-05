"""
=========================================================
SecurePass Pro
Module : history.py

Description:
Stores, displays, and manages password history.

Author : Garvit Bansal
=========================================================
"""

import os
from datetime import datetime

# History File
HISTORY_FILE = "passwords.txt"


def save_password(password, strength):
    """
    Save password with timestamp and strength.
    """

    current_time = datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")

    with open(HISTORY_FILE, "a") as file:

        file.write("=" * 60 + "\n")
        file.write(f"Date & Time : {current_time}\n")
        file.write(f"Password    : {password}\n")
        file.write(f"Strength    : {strength}\n")
        file.write("=" * 60 + "\n\n")


def view_history():
    """
    Display saved password history.
    """

    if not os.path.exists(HISTORY_FILE):

        print("\nNo history file found.")
        return

    if os.path.getsize(HISTORY_FILE) == 0:

        print("\nPassword history is empty.")
        return

    print("\n" + "=" * 65)
    print("                 PASSWORD HISTORY")
    print("=" * 65)

    with open(HISTORY_FILE, "r") as file:

        print(file.read())


def delete_history():
    """
    Delete all password history.
    """

    if not os.path.exists(HISTORY_FILE):

        print("\nHistory file does not exist.")
        return

    with open(HISTORY_FILE, "w") as file:

        file.write("")

    print("\nPassword history deleted successfully.")


def total_passwords():
    """
    Count saved passwords.
    """

    if not os.path.exists(HISTORY_FILE):

        return 0

    count = 0

    with open(HISTORY_FILE, "r") as file:

        for line in file:

            if line.startswith("Password"):
                count += 1

    return count


def latest_password():
    """
    Display the latest generated password.
    """

    if not os.path.exists(HISTORY_FILE):

        print("\nNo password history found.")
        return

    with open(HISTORY_FILE, "r") as file:

        lines = file.readlines()

    password = None
    strength = None
    date = None

    for line in reversed(lines):

        if line.startswith("Strength") and strength is None:
            strength = line.split(":", 1)[1].strip()

        elif line.startswith("Password") and password is None:
            password = line.split(":", 1)[1].strip()

        elif line.startswith("Date") and date is None:
            date = line.split(":", 1)[1].strip()

        if password and strength and date:
            break

    if password:

        print("\nLatest Password")
        print("-" * 40)
        print("Date      :", date)
        print("Password  :", password)
        print("Strength  :", strength)


def history_statistics():
    """
    Display history statistics.
    """

    print("\nHistory Statistics")
    print("-" * 40)

    print("Total Passwords Generated :", total_passwords())


# Testing
if __name__ == "__main__":

    save_password("Abc@12345", "🟢 Strong")
    save_password("XyZ#98765", "🟢 Very Strong")

    view_history()

    history_statistics()

    latest_password()