
# HotspotOS - Wi-Fi Package Manager

# 1. Store our Wi-Fi packages
packages = [
    {
        "name": "Hourly",
        "duration": "1 hour",
        "price": 10
    },
    {
        "name": "Daily",
        "duration": "24 hours",
        "price": 60
    },
    {
        "name": "Weekly",
        "duration": "7 days",
        "price": 200
    }
]


# 2. Create a function to display packages
def show_packages():

    print("\n========== HOTSPOTOS ==========")
    print("       AVAILABLE PACKAGES")
    print("==============================")

    # 3. Display each package
    for package in packages:

        print("Package:", package["name"])
        print("Duration:", package["duration"])
        print("Price: KES", package["price"])
        print("------------------------------")

    print("Total packages:", len(packages))


# 4. Run the function
show_packages()
