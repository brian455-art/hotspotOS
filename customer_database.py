
# HotspotOS - Permanent Customer Records

import json
import os

# Name of our customer database file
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

print("================================")
print(" HOTSPOTOS CUSTOMER REGISTRATION")
print("================================")

# Collect customer information
name = input("Enter customer name: ").strip()
phone = input("Enter phone number: ").strip()

# Display available packages
print("\nAvailable packages:")

for number, package in packages.items():
    print(number, "-", package["name"], "- KES", package["price"])

choice = input("\nChoose a package (1, 2 or 3): ").strip()

# Validate the package selection
if choice in packages and name and phone:

    selected_package = packages[choice]

    # Create a customer record
    customer = {
        "name": name,
        "phone": phone,
        "package": selected_package["name"],
        "price": selected_package["price"]
    }

    # Add the new customer
    customers.append(customer)

    # Save all customers to the JSON file
    with open(DATABASE_FILE, "w") as file:
        json.dump(customers, file, indent=4)

    print("\nCustomer registered successfully!")
    print("Name:", name)
    print("Phone:", phone)
    print("Package:", selected_package["name"])
    print("Price: KES", selected_package["price"])
    print("Customer records saved!")

else:
    print("\nRegistration failed.")
    print("Please enter a name, phone number and valid package.")
