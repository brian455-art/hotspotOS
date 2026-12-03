
def record_payment(connection):
    try:
        customer_id = int(input("Customer ID: "))
    except ValueError:
        print("Enter a valid customer ID.")
        return

    customer = connection.execute("""
        SELECT * FROM customers WHERE id = ?
    """, (customer_id,)).fetchone()

    if customer is None:
        print("Customer not found.")
        return

    try:
        amount = float(input("Amount received (KES): "))
    except ValueError:
        print("Enter a valid amount.")
        return

    if amount <= 0:
        print("Amount must be greater than zero.")
        return

    reference = input("Payment reference (or DEMO): ").strip()
    status = input("Payment status (Paid/Pending): ").strip().capitalize()

    if status not in ("Paid", "Pending"):
        print("Status must be Paid or Pending.")
        return

    connection.execute("""
        INSERT INTO hotspot_payments
        (customer_id, amount, status, reference)
        VALUES (?, ?, ?, ?)
    """, (customer_id, amount, status, reference))

    connection.commit()
    print("Payment record saved.")


def view_payments(connection):
    payments = connection.execute("""
        SELECT hotspot_payments.*, customers.name, customers.phone
        FROM hotspot_payments
        JOIN customers
        ON hotspot_payments.customer_id = customers.id
        ORDER BY hotspot_payments.id DESC
    """).fetchall()

    print("\n--- PAYMENT RECORDS ---")

    if not payments:
        print("No payments recorded.")
        return

    for payment in payments:
        print(
            f"Payment ID: {payment['id']} | "
            f"Customer: {payment['name']} | "
            f"Amount: KES {payment['amount']} | "
            f"Status: {payment['status']} | "
            f"Reference: {payment['reference']}"
        )
