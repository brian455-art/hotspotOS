
# HotspotOS - Customer Registration with Duplicate Protection

import json
import os

DATABASE_FILE = "customers.json"

# Available Wi-Fi packages
packages = {
    "1": {"name": "Hourly", "price": 10},
    "2": {"name": "Daily", "price": 60},
    "3": {"name": "Weekly", "price": 200}
}


# Load existing customers
if os.path.exists(DATABASE_FILE):

    with open(DATABASE_FILE, "r") as file:
        customers = json.load(file)

else:
    customers = []


print("\n================================")
print("    HOTSPOTOS CUSTOMER REGISTRATION")
print("================================")

# Collect customer information
name = input("Enter customer name: ").strip()
phone = input("Enter phone number: ").strip()


# Check for empty information
if not name or not phone:

    print("\nRegistration failed.")
    print("Name and phone number are required.")

else:

    # Check whether the phone number already exists
    duplicate = False

    for customer in customers:

        if customer["phone"] == phone:

            duplicate = True
            break


    # Reject duplicate customers
    if duplicate:

        print("\nRegistration rejected!")
        print("This phone number is already registered.")

    else:

        # Display available packages
        print("\nAvailable packages:")

        for number, package in packages.items():

            print(number, "-", package["name"], "- KES", package["price"])


        choice = input("\nChoose a package (1, 2 or 3): ").strip()


        if choice in packages:

            selected_package = packages[choice]

            # Create the customer record
            customer = {
                "name": name,
                "phone": phone,
                "package": selected_package["name"],
                "price": selected_package["price"]
            }

            # Add the customer
            customers.append(customer)

            # Save the database
            with open(DATABASE_FILE, "w") as file:

                json.dump(customers, file, indent=4)

            print("\nCustomer registered successfully!")
            print("Name:", name)
            print("Phone:", phone)
            print("Package:", selected_package["name"])
            print("Price: KES", selected_package["price"])

        else:

            print("\nInvalid package selection.")
            print("Please select 1, 2 or 3.")
