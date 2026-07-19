import pickle
from pathlib import Path

SESSION_FILE = Path("../config/garmin_session.pkl")

with open(SESSION_FILE, "rb") as f:
    api = pickle.load(f)

print("Session loaded!")

activity = api.get_last_activity()

print(activity)
