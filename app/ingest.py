from app.collector import collect
from app.save_sleep import save_sleep


def main():
    print("=" * 50)
    print("GARMIN INGEST")
    print("=" * 50)

    print("\n[1/2] Collect Garmin data...")
    collect()

    print("\n[2/2] Save sleep...")
    save_sleep()

    print("\nDone.")


if __name__ == "__main__":
    main()
