from .daily import send_once_per_day
from .telegram import send_message


def notify(text: str) -> bool:
    """
    Send a notification using the configured notification channel.
    """
    return send_message(text)
