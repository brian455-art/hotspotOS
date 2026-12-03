
import sqlite3

DATABASE = "hotspotos.db"


def get_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


def setup_database():
    connection = get_connection()
    cursor = connection.cursor()

    # Keep customer records in the existing customers table.
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS customers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            phone TEXT NOT NULL UNIQUE,
            package TEXT NOT NULL,
            price REAL NOT NULL
        )
    """)

    # A separate table for Wi-Fi packages.
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS hotspot_packages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL UNIQUE,
            duration TEXT NOT NULL,
            price REAL NOT NULL
        )
    """)

    # A separate table for payment records.
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS hotspot_payments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_id INTEGER NOT NULL,
            amount REAL NOT NULL,
            status TEXT NOT NULL,
            reference TEXT,
            FOREIGN KEY (customer_id) REFERENCES customers(id)
        )
    """)

    sample_packages = [
        ("Hourly", "1 hour", 10),
        ("Daily", "24 hours", 60),
        ("Weekly", "7 days", 200)
    ]

    cursor.executemany("""
        INSERT OR IGNORE INTO hotspot_packages
        (name, duration, price)
        VALUES (?, ?, ?)
    """, sample_packages)

    connection.commit()
    connection.close()


if __name__ == "__main__":
    setup_database()
    print("HotspotOS database is ready!")
