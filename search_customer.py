
# HotspotOS - Customer Search System

import json
import os

DATABASE_FILE = "customers.json"


# Step 1: Load customer records
if os.path.exists(DATABASE_FILE):

    with open(DATABASE_FILE, "r") as file:
        customers = json.load(file)

else:
    customers = []


# Step 2: Display program heading
print("\n================================")
print("       HOTSPOTOS CUSTOMER SEARCH")
print("================================")


# Step 3: Ask for the customer's phone number
search_phone = input("Enter customer phone number: ").strip()


# Step 4: Search for the customer
found_customer = None

for customer in customers:

    if customer["phone"] == search_phone:

        found_customer = customer
        break


# Step 5: Display the result
if found_customer is not None:

    print("\nCUSTOMER FOUND!")
    print("------------------------------")

    print("Name:", found_customer["name"])
    print("Phone:", found_customer["phone"])
    print("Package:", found_customer["package"])
    print("Price: KES", found_customer["price"])

else:

    print("\nCustomer not found.")
    print("Please check the phone number.")

print("================================")
