import fcntl
from pathlib import Path

from .telegram import send_message


STATE_FILE = Path("data/state/notified_dates.txt")


def send_once_per_day(text: str, report_date: str) -> bool:
    """Send a notification once for each daily summary date."""
    STATE_FILE.parent.mkdir(parents=True, exist_ok=True)

    with STATE_FILE.open("a+", encoding="utf-8") as state_file:
        fcntl.flock(state_file, fcntl.LOCK_EX)
        state_file.seek(0)
        notified_dates = {
            line.strip()
            for line in state_file
            if line.strip()
        }

        if report_date in notified_dates:
            print(f"Notification for {report_date} already sent; skipped.")
            return False

        if not send_message(text):
            return False

        state_file.write(f"{report_date}\n")
        state_file.flush()

    return True
