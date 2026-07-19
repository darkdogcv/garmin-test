from garminconnect import Garmin
from getpass import getpass
from pathlib import Path
import pickle

SESSION_FILE = Path("../config/garmin_session.pkl")

email = input("Garmin email: ")
password = getpass("Garmin password: ")

print("\nConnecting to Garmin...")

api = Garmin(email, password)
api.login()

# Зберігаємо об'єкт сесії
with open(SESSION_FILE, "wb") as f:
    pickle.dump(api, f)

print(f"\n✅ Session saved to {SESSION_FILE}")
