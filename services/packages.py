def view_packages(connection):
    packages = connection.execute("""
        SELECT * FROM hotspot_packages ORDER BY id
    """).fetchall()

    print("\n--- WI-FI PACKAGES ---")

    if not packages:
        print("No packages found.")
        return

    for package in packages:
        print(
            f"{package['id']}. {package['name']} | "
            f"{package['duration']} | KES {package['price']}"
        )