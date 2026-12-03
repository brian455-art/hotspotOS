

from database import get_connection, setup_database

from services.customers import (
    register_customer,
    view_customers,
    search_customer
)

from services.packages import view_packages

from services.payments import (
    record_payment,
    view_payments
)

from services.reports import show_report


def main():
    setup_database()
    connection = get_connection()

    try:
        while True:
            print("\n==============================")
            print("       HOTSPOTOS SYSTEM")
            print("==============================")
            print("1. View Wi-Fi packages")
            print("2. Register customer")
            print("3. View customers")
            print("4. Search customer")
            print("5. Record payment")
            print("6. View payments")
            print("7. Business report")
            print("0. Exit")

            choice = input("\nChoose an option: ").strip()

            if choice == "1":
                view_packages(connection)

            elif choice == "2":
                register_customer(connection)

            elif choice == "3":
                view_customers(connection)

            elif choice == "4":
                search_customer(connection)

            elif choice == "5":
                record_payment(connection)

            elif choice == "6":
                view_payments(connection)

            elif choice == "7":
                show_report(connection)

            elif choice == "0":
                print("Thank you for using HotspotOS!")
                break

            else:
                print("Invalid option. Choose from the menu.")

    finally:
        connection.close()


if __name__ == "__main__":
    main()
