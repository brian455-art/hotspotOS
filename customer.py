
# HotspotOS - Customer Registration System

# Store registered customers
customers = []

# Available Wi-Fi packages
packages = {
    "1": {"name": "Hourly", "price": 10},
    "2": {"name": "Daily", "price": 60},
    "3": {"name": "Weekly", "price": 200}
}

print("================================")
print("     HOTSPOTOS CUSTOMER SYSTEM")
print("================================")

# Collect customer information
customer_name = input("Enter customer name: ")
phone_number = input("Enter phone number: ")

# Display available packages
print("\nAvailable Wi-Fi packages:")

for number, package in packages.items():
    print(number, "-", package["name"], "- KES", package["price"])

# Select a package
choice = input("\nChoose a package (1, 2 or 3): ")

# Check the selection
if choice in packages:

    selected_package = packages[choice]

    # Create customer record
    customer = {
        "name": customer_name,
        "phone": phone_number,
        "package": selected_package["name"],
        "price": selected_package["price"]
    }

    # Save customer in our list
    customers.append(customer)

    print("\nCustomer registered successfully!")
    print("Name:", customer["name"])
    print("Phone:", customer["phone"])
    print("Package:", customer["package"])
    print("Amount: KES", customer["price"])

else:
    print("Invalid package selection. Please try again.")
