from garminconnect import Garmin
from getpass import getpass

email = input("Garmin email: ")
password = getpass("Garmin password: ")

try:
    client = Garmin(email, password)
    client.login()

    print("\n✅ Login successful!\n")

    print("Available methods:\n")

    methods = [m for m in dir(client) if m.startswith("get_")]

    for m in sorted(methods):
        print(m)

except Exception as e:
    print("\n❌ Login failed")
    print(e)
