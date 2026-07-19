from database import create_tables
from login import user_login, create_user_login


def main():
    while True:
        create_tables()

        user_input = input(
            "1. Login\n2. Register\n3. Exit\n\nChoose one of the options (1 -3):"
        )

        if user_input == "1":
            user_login()

        elif user_input == "2":
            create_user_login()
        elif user_input == "3":
            print("Exiting the program...")
            break
        else:
            print("Invalid option. Please choose a valid option (1-3).")


if __name__ == "__main__":
    main()
