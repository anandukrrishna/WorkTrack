"""analytics.py - simple statistics about the work orders."""

from datetime import date

from validation import VALID_PRIORITIES, VALID_STATUSES


def count_by_status(orders):
    """Return a dictionary like {"open": 2, "in_progress": 0, "closed": 1}."""
    counts = {}
    for status in VALID_STATUSES:
        counts[status] = 0
    for order in orders:
        counts[order["status"]] = counts.get(order["status"], 0) + 1
    return counts


def count_by_priority(orders):
    """Return a dictionary like {"low": 1, "medium": 0, "high": 2}."""
    counts = {}
    for priority in VALID_PRIORITIES:
        counts[priority] = 0
    for order in orders:
        counts[order["priority"]] = counts.get(order["priority"], 0) + 1
    return counts


def find_overdue(orders, today=None):
    """Return orders whose due date has passed and are not closed."""
    if today is None:
        today = date.today()

    overdue = []
    for order in orders:
        due_text = order.get("due_date", "")
        if due_text == "" or order["status"] == "closed":
            continue
        try:
            due_date = date.fromisoformat(due_text)
        except ValueError:
            continue  # skip a badly written date
        if due_date < today:
            overdue.append(order)
    return overdue


def find_duplicate_ids(orders):
    """Return a list of IDs that appear more than once."""
    seen = []
    duplicates = []
    for order in orders:
        order_id = order["id"]
        if order_id in seen:
            if order_id not in duplicates:
                duplicates.append(order_id)
        else:
            seen.append(order_id)
    return duplicates


def show_analytics(orders):
    """Print all the analytics in a readable way."""
    print("\n===== WorkTrack Analytics =====")
    print(f"Total work orders: {len(orders)}")

    print("\nBy status:")
    for status, count in count_by_status(orders).items():
        print(f"  {status:<12} {count}")

    print("\nBy priority:")
    for priority, count in count_by_priority(orders).items():
        print(f"  {priority:<12} {count}")

    print("\nOverdue work orders:")
    overdue = find_overdue(orders)
    if len(overdue) == 0:
        print("  None")
    for order in overdue:
        print(f"  [{order['id']}] {order['title']} (due {order['due_date']})")

    print("\nDuplicate IDs:")
    duplicates = find_duplicate_ids(orders)
    if len(duplicates) == 0:
        print("  None")
    else:
        print("  " + ", ".join(str(order_id) for order_id in duplicates))
    print("===============================")
