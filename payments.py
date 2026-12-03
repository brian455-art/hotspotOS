
# HotspotOS - Payment Management System

import json
import os
from datetime import datetime

CUSTOMER_FILE = "customers.json"
PAYMENT_FILE = "payments.json"


# Load customer records
if os.path.exists(CUSTOMER_FILE):
    with open(CUSTOMER_FILE, "r") as file:
        customers = json.load(file)
else:
    customers = []


# Load existing payment records
if os.path.exists(PAYMENT_FILE):
    with open(PAYMENT_FILE, "r") as file:
        payments = json.load(file)
else:
    payments = []


print("\n================================")
print("     HOTSPOTOS PAYMENT SYSTEM")
print("================================")

# Ask which customer is paying
phone = input("Enter customer phone number: ").strip()

# Find the customer
found_customer = None

for customer in customers:
    if customer["phone"] == phone:
        found_customer = customer
        break


if found_customer is None:

    print("\nCustomer not found.")
    print("Register the customer before recording payment.")

else:

    print("\nCustomer:", found_customer["name"])
    print("Package:", found_customer["package"])
    print("Amount due: KES", found_customer["price"])

    print("\nChoose payment status:")
    print("1. Paid")
    print("2. Pending")

    choice = input("Enter 1 or 2: ").strip()

    if choice == "1":
        status = "Paid"
    elif choice == "2":
        status = "Pending"
    else:
        status = None

    if status is None:

        print("\nInvalid selection. No payment recorded.")

    else:

        reference = input(
            "Enter transaction reference (or press Enter to skip): "
        ).strip()

        payment = {
            "customer_name": found_customer["name"],
            "phone": found_customer["phone"],
            "package": found_customer["package"],
            "amount": found_customer["price"],
            "status": status,
            "reference": reference,
            "recorded_at": datetime.now().isoformat(timespec="seconds")
        }

        # Add payment to the payment list
        payments.append(payment)

        # Save payment records
        with open(PAYMENT_FILE, "w") as file:
            json.dump(payments, file, indent=4)

        print("\nPayment record saved successfully!")
        print("Customer:", payment["customer_name"])
        print("Amount: KES", payment["amount"])
        print("Status:", payment["status"])
        print("Reference:", payment["reference"] or "Not provided")

print("\n================================")
