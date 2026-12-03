
# HotspotOS - Payment Report

import json
import os

PAYMENT_FILE = "payments.json"

# Load payment records
if os.path.exists(PAYMENT_FILE):
    with open(PAYMENT_FILE, "r") as file:
        payments = json.load(file)
else:
    payments = []


# Starting totals
paid_total = 0
pending_total = 0
paid_count = 0
pending_count = 0

print("\n================================")
print("       HOTSPOTOS PAYMENT REPORT")
print("================================")

# Display every payment
for payment in payments:

    print("\nCustomer:", payment["customer_name"])
    print("Phone:", payment["phone"])
    print("Amount: KES", payment["amount"])
    print("Status:", payment["status"])

    if payment["status"] == "Paid":
        paid_total += payment["amount"]
        paid_count += 1

    elif payment["status"] == "Pending":
        pending_total += payment["amount"]
        pending_count += 1


# Display financial summary
print("\n========== SUMMARY ==========")

print("Total payment records:", len(payments))
print("Completed payments:", paid_count)
print("Pending payments:", pending_count)

print("Collected revenue: KES", paid_total)
print("Pending amount: KES", pending_total)

print("=============================")
