import os

import requests
from dotenv import load_dotenv


def main():
    load_dotenv()

    token = os.getenv("TELEGRAM_BOT_TOKEN")
    chat_id = os.getenv("TELEGRAM_CHAT_ID")

    if not token:
        print("Missing TELEGRAM_BOT_TOKEN")
        return

    if not chat_id:
        print("Missing TELEGRAM_CHAT_ID")
        return

    response = requests.post(
        f"https://api.telegram.org/bot{token}/sendMessage",
        json={
            "chat_id": chat_id,
            "text": "🚀 Garmin AI Coach успішно налаштований.",
        },
        timeout=10,
    )

    if response.ok:
        print("Telegram message sent successfully.")
    else:
        print("Telegram error:")
        print(response.text)


if __name__ == "__main__":
    main()