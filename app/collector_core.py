import json
from pathlib import Path

OUTPUT_DIR = Path("data/raw")


def collect_one(api, source_name, method_name, day):
    """
    Collect one Garmin source for one day.
    """

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    method = getattr(api, method_name)

    if source_name == "activity":
        data = method()
    else:
        data = method(day)

    folder = OUTPUT_DIR / source_name
    folder.mkdir(parents=True, exist_ok=True)

    filename = folder / f"{day}.json"

    with open(filename, "w", encoding="utf8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

    return filename
