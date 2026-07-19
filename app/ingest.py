from app.collector import collect
from app.save_sleep import save_sleep
from app.save_hrv import save_hrv
from app.save_summary import save_summary


def main():
    print("=" * 50)
    print("GARMIN INGEST")
    print("=" * 50)

    print("\n[1/4] Collect Garmin data...")
    collect()

    print("\n[2/4] Save sleep...")
    save_sleep()

    print("\n[3/4] Save HRV...")
    save_hrv()

    print("\n[4/4] Save summary...")
    save_summary()

    print("\nDone.")


if __name__ == "__main__":
    main()
