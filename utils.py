"""
=========================================================
SecurePass Pro
Module : utils.py

Description:
Contains utility/helper functions used throughout
the SecurePass Pro application.

Author : Garvit Bansal
=========================================================
"""

import os
from datetime import datetime


# -------------------------------------------------------
# Clear Screen
# -------------------------------------------------------

def clear_screen():
    """
    Clears the terminal screen.
    Works on both Windows and Linux/Mac.
    """
    os.system("cls" if os.name == "nt" else "clear")


# -------------------------------------------------------
# Header
# -------------------------------------------------------

def print_header():
    """
    Prints the project banner.
    """

    print("=" * 65)
    print("              🔐 SecurePass Pro")
    print("      Professional Password Generator")
    print("=" * 65)
    print("Generate Secure • Strong • Random Passwords")
    print("-" * 65)
    print()


# -------------------------------------------------------
# Footer
# -------------------------------------------------------

def print_footer():

    print()
    print("-" * 65)
    print("Thank you for using SecurePass Pro")
    print("-" * 65)


# -------------------------------------------------------
# Current Date & Time
# -------------------------------------------------------

def current_datetime():

    return datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")


# -------------------------------------------------------
# Input Validation
# -------------------------------------------------------

def get_positive_integer(message):

    while True:

        try:

            number = int(input(message))

            if number > 0:
                return number

            print("Please enter a positive number.")

        except ValueError:

            print("Invalid input. Please enter numbers only.")


# -------------------------------------------------------
# Confirmation
# -------------------------------------------------------

def confirm(message):

    while True:

        choice = input(message).lower()

        if choice in ("y", "yes"):
            return True

        elif choice in ("n", "no"):
            return False

        print("Please enter Y or N.")


# -------------------------------------------------------
# Display Password Box
# -------------------------------------------------------

def display_password(password):

    print()
    print("=" * 45)
    print("Generated Password")
    print("=" * 45)
    print(password)
    print("=" * 45)


# -------------------------------------------------------
# Pause
# -------------------------------------------------------

def pause():

    input("\nPress Enter to continue...")


# -------------------------------------------------------
# About Project
# -------------------------------------------------------

def about_project():

    print("""
=========================================================

                SecurePass Pro

Version : 1.0

Language : Python 3

Developer : Garvit Bansal

Description

SecurePass Pro is a professional password
generation system developed using Python.

Features

✔ Strong Password Generation

✔ Password Strength Analysis

✔ Password History

✔ Generate Multiple Passwords

✔ Input Validation

✔ Exception Handling

✔ Modular Programming

✔ File Handling

=========================================================
""")


# -------------------------------------------------------
# Decorative Line
# -------------------------------------------------------

def line():

    print("-" * 65)


# -------------------------------------------------------
# Testing
# -------------------------------------------------------

if __name__ == "__main__":

    clear_screen()

    print_header()

    print("Current Date & Time :", current_datetime())

    line()

    password = "A@2Bc#9LmP"

    display_password(password)

    print_footer()