
def show_report(connection):
    customer_count = connection.execute("""
        SELECT COUNT(*) FROM customers
    """).fetchone()[0]

    paid_total = connection.execute("""
        SELECT COALESCE(SUM(amount), 0)
        FROM hotspot_payments
        WHERE status = 'Paid'
    """).fetchone()[0]

    pending_total = connection.execute("""
        SELECT COALESCE(SUM(amount), 0)
        FROM hotspot_payments
        WHERE status = 'Pending'
    """).fetchone()[0]

    print("\n--- HOTSPOTOS BUSINESS REPORT ---")
    print(f"Total customers: {customer_count}")
    print(f"Recorded paid amount: KES {paid_total:.2f}")
    print(f"Pending amount: KES {pending_total:.2f}")
