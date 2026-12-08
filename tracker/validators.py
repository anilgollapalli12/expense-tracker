from datetime import datetime
from tracker.models import CATEGORIES


def validate_amount(text):
    try:
        amount = float(text)
    except ValueError:
        raise ValueError("Amount must be a number.")
    if amount <= 0:
        raise ValueError("Amount must be greater than 0.")
    return amount


def validate_date(text):
    try:
        datetime.strptime(text, "%Y-%m-%d")
    except ValueError:
        raise ValueError("Date must be in YYYY-MM-DD format.")
    return text


def validate_category(text):
    text = text.strip().title()
    if text not in CATEGORIES:
        raise ValueError(f"Category must be one of {CATEGORIES}")
    return text