"""storage.py - saves and loads work orders using a JSON file."""

import json
from pathlib import Path

# data/work_orders.json, next to this file
DATA_FILE = Path(__file__).parent / "data" / "work_orders.json"


def load_work_orders(file_path=DATA_FILE):
    """Read work orders from the JSON file.

    - File missing -> empty list.
    - File unreadable or not valid JSON -> ValueError / OSError.
    """
    file_path = Path(file_path)
    if not file_path.exists():
        return []

    text = file_path.read_text(encoding="utf-8")
    if text.strip() == "":
        return []

    try:
        orders = json.loads(text)
    except json.JSONDecodeError:
        raise ValueError(f"{file_path} is not valid JSON.")

    if not isinstance(orders, list):
        raise TypeError(f"{file_path} must contain a list of work orders.")
    return orders


def save_work_orders(orders, file_path=DATA_FILE):
    """Write work orders to the JSON file. Returns True if it worked."""
    file_path = Path(file_path)
    try:
        file_path.parent.mkdir(parents=True, exist_ok=True)  # create data folder
        text = json.dumps(orders, indent=2)
        file_path.write_text(text, encoding="utf-8")
        return True
    except OSError as error:
        print(f"Error: could not save work orders ({error}).")
        return False
