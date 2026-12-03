
# HotspotOS - Customer and Sales Reports

import json
import os

DATABASE_FILE = "customers.json"


# Step 1: Load customer records
if os.path.exists(DATABASE_FILE):

    with open(DATABASE_FILE, "r") as file:
        customers = json.load(file)

else:
    customers = []


# Step 2: Display the report heading
print("\n====================================")
print("       HOTSPOTOS BUSINESS REPORT")
print("====================================")


# Step 3: Count registered customers
total_customers = len(customers)

print("\nTOTAL REGISTERED CUSTOMERS:", total_customers)


# Step 4: Display every customer
print("\nCUSTOMER LIST")
print("------------------------------------")

for customer in customers:

    print("Name:", customer["name"])
    print("Phone:", customer["phone"])
    print("Package:", customer["package"])
    print("Price: KES", customer["price"])
    print("------------------------------------")


# Step 5: Calculate the total package value
total_sales = 0

for customer in customers:

    total_sales = total_sales + customer["price"]


# Step 6: Display the summary
print("\nBUSINESS SUMMARY")
print("------------------------------------")
print("Registered customers:", total_customers)
print("Total package value: KES", total_sales)

if total_customers > 0:

    average_value = total_sales / total_customers

    print("Average package value: KES", average_value)

else:

    print("Average package value: KES 0")

print("====================================")
print("       END OF HOTSPOTOS REPORT")
print("====================================")
