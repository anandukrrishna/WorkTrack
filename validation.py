"""validation.py - checks user input.

Every function returns the clean value if the input is fine.
If the input is bad, it raises ValueError with a helpful message.
"""

from datetime import datetime

VALID_STATUSES = ["open", "in_progress", "closed"]
VALID_PRIORITIES = ["low", "medium", "high"]


def validate_id(text):
    """ID must be a positive whole number. Returns it as an int."""
    try:
        order_id = int(str(text).strip())
    except ValueError:
        raise ValueError("ID must be a whole number, for example 101.")
    if order_id <= 0:
        raise ValueError("ID must be greater than 0.")
    return order_id


def validate_title(text):
    """Title must not be empty."""
    title = text.strip()
    if title == "":
        raise ValueError("Title cannot be empty.")
    return title


def validate_status(text):
    """Status must be open, in_progress or closed."""
    status = text.strip().lower()
    if status not in VALID_STATUSES:
        raise ValueError("Status must be one of: " + ", ".join(VALID_STATUSES))
    return status


def validate_priority(text):
    """Priority must be low, medium or high."""
    priority = text.strip().lower()
    if priority not in VALID_PRIORITIES:
        raise ValueError("Priority must be one of: " + ", ".join(VALID_PRIORITIES))
    return priority


def validate_due_date(text):
    """Due date is optional. If given, it must look like YYYY-MM-DD."""
    text = text.strip()
    if text == "":
        return ""
    try:
        parsed_date = datetime.strptime(text, "%Y-%m-%d")
    except ValueError:
        raise ValueError("Due date must be in YYYY-MM-DD format, for example 2026-12-10.")
    return parsed_date.date().isoformat()
