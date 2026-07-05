from generator import generate_password
from strength import check_strength
from history import save_password, view_history, delete_history
from utils import clear_screen, print_header


def generate_single():
    try:
        length = int(input("\nEnter Password Length (Minimum 4): "))

        if length < 4:
            print("\nPassword length must be at least 4.")
            return

        password = generate_password(length)

        print("\nGenerated Password")
        print("-" * 30)
        print(password)

        strength = check_strength(password)

        print("\nPassword Strength :", strength)

        save_password(password, strength)

        print("\nPassword saved successfully.")

    except ValueError:
        print("\nPlease enter a valid number.")


def generate_multiple():
    try:
        count = int(input("\nHow many passwords do you want? "))
        length = int(input("Enter Password Length : "))

        if count <= 0 or length < 4:
            print("\nInvalid Input.")
            return

        print("\nGenerated Passwords")
        print("-" * 50)

        for i in range(count):

            password = generate_password(length)
            strength = check_strength(password)

            print(f"{i+1}. {password}  ({strength})")

            save_password(password, strength)

    except ValueError:
        print("\nInvalid Input.")


def about():
    print("""
====================================================

        SecurePass Pro

Version : 1.0

Developed Using Python

Features

✔ Strong Password Generator
✔ Password Strength Analyzer
✔ Password History
✔ Generate Multiple Passwords
✔ File Handling
✔ Modular Programming
✔ Exception Handling

====================================================
""")


def main():

    while True:

        print_header()

        print("1. Generate Password")
        print("2. Generate Multiple Passwords")
        print("3. Check Password Strength")
        print("4. View Password History")
        print("5. Delete Password History")
        print("6. About Project")
        print("7. Exit")

        choice = input("\nEnter Your Choice : ")

        clear_screen()

        if choice == "1":

            generate_single()

        elif choice == "2":

            generate_multiple()

        elif choice == "3":

            password = input("Enter Password : ")

            result = check_strength(password)

            print("\nPassword Strength :", result)

        elif choice == "4":

            view_history()

        elif choice == "5":

            confirm = input(
                "\nAre you sure you want to delete history? (y/n): "
            )

            if confirm.lower() == "y":
                delete_history()

        elif choice == "6":

            about()

        elif choice == "7":

            print("\nThank you for using SecurePass Pro.")
            break

        else:

            print("\nInvalid Choice.")

        input("\nPress Enter to Continue...")
        clear_screen()


if __name__ == "__main__":
    main()