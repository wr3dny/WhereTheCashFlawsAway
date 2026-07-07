import sys
from datetime import date


def add_record():
    date_input = input("Enter date (YYYY-MM-DD): ")
    try:
        record_date = date.fromisoformat(date_input)
    except ValueError:
        print("Invalid date format. Please use YYYY-MM-DD.")
        return

    shop_input = input("Enter product name (ex: ): ")
    user_input = input("Enter product description (ex: ): ")
    cash_input = input("Enter product price (ex: ): ")


def menu():
    print("Select an option:")
    print("1. Add record")
    print("2. Remove record")
    print("3. Edit record")
    print("4. Exit")

    while True:
        option = input("> ")
        if option == "1":
            add_record()
        elif option == "2":
            pass
        elif option == "3":
            pass
        elif option == "4":
            sys.exit()


if "__name__" == "__main__":
    menu()
