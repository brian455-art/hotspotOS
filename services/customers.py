
def register_customer(connection):
    name = input("Customer name: ").strip()
    phone = input("Phone number: ").strip()

    if not name or not phone:
        print("Name and phone number are required.")
        return

    packages = connection.execute("""
        SELECT * FROM hotspot_packages ORDER BY id
    """).fetchall()

    print("\nAvailable packages:")
    for package in packages:
        print(
            f"{package['id']}. {package['name']} - "
            f"{package['duration']} - KES {package['price']}"
        )

    try:
        package_id = int(input("Choose package ID: "))
    except ValueError:
        print("Please enter a valid package number.")
        return

    package = connection.execute("""
        SELECT * FROM hotspot_packages WHERE id = ?
    """, (package_id,)).fetchone()

    if package is None:
        print("Package not found.")
        return

    try:
        connection.execute("""
            INSERT INTO customers (name, phone, package, price)
            VALUES (?, ?, ?, ?)
        """, (name, phone, package["name"], package["price"]))

        connection.commit()
        print(f"{name} registered successfully!")

    except Exception as error:
        print("Could not register customer:", error)


def view_customers(connection):
    customers = connection.execute("""
        SELECT * FROM customers ORDER BY id
    """).fetchall()

    print("\n--- REGISTERED CUSTOMERS ---")

    if not customers:
        print("No customers found.")
        return

    for customer in customers:
        print(
            f"ID: {customer['id']} | "
            f"Name: {customer['name']} | "
            f"Phone: {customer['phone']} | "
            f"Package: {customer['package']} | "
            f"Price: KES {customer['price']}"
        )


def search_customer(connection):
    phone = input("Enter customer phone number: ").strip()

    customer = connection.execute("""
        SELECT * FROM customers WHERE phone = ?
    """, (phone,)).fetchone()

    if customer:
        print("\nCustomer found:")
        print(dict(customer))
    else:
        print("Customer not found.")
