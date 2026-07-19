import pickle
import json
import sys
from pathlib import Path
from datetime import date

SESSION_FILE = Path("../config/garmin_session.pkl")
OUTPUT_DIR = Path("../output")

with open(SESSION_FILE, "rb") as f:
    api = pickle.load(f)

today = date.today().isoformat()

METHODS = {
    "sleep": lambda: api.get_sleep_data(today),
    "hrv": lambda: api.get_hrv_data(today),
    "body": lambda: api.get_body_battery(today),
    "stress": lambda: api.get_stress_data(today),
    "readiness": lambda: api.get_training_readiness(today),
    "morning": lambda: api.get_morning_training_readiness(today),
    "status": lambda: api.get_training_status(),
    "summary": lambda: api.get_user_summary(today),
    "activity": lambda: api.get_last_activity(),
    "race": lambda: api.get_race_predictions(),
    "endurance": lambda: api.get_endurance_score(),
    "running": lambda: api.get_running_tolerance(),
    "max": lambda: api.get_max_metrics(),
}

if len(sys.argv) < 2:
    print("Available:")
    for k in METHODS:
        print(" -", k)
    sys.exit(1)

name = sys.argv[1]

if name not in METHODS:
    print("Unknown method")
    sys.exit(1)

result = METHODS[name]()

OUTPUT_DIR.mkdir(exist_ok=True)

outfile = OUTPUT_DIR / f"{name}.json"

with open(outfile, "w", encoding="utf8") as f:
    json.dump(result, f, indent=2, ensure_ascii=False)

print(f"\nSaved -> {outfile}")
