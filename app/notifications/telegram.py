import os

import requests
from dotenv import load_dotenv


def send_message(text: str) -> bool:
    """
    Send a text message to the configured Telegram chat.

    Returns:
        True if the message was sent successfully.
        False otherwise.
    """
    load_dotenv()

    token = os.getenv("TELEGRAM_BOT_TOKEN")
    chat_id = os.getenv("TELEGRAM_CHAT_ID")

    if not token:
        print("Missing TELEGRAM_BOT_TOKEN")
        return False

    if not chat_id:
        print("Missing TELEGRAM_CHAT_ID")
        return False

    response = requests.post(
        f"https://api.telegram.org/bot{token}/sendMessage",
        json={
            "chat_id": chat_id,
            "text": text,
        },
        timeout=10,
    )

    if response.ok:
        return True

    print("Telegram error:")
    print(response.text)
    return False