"""operations.py - add, find, update, close and filter work orders.

All functions work on a list of work-order dictionaries.
Bad input raises ValueError (main.py catches it and shows the message).
"""

from models import create_work_order
from validation import (
    validate_due_date,
    validate_id,
    validate_priority,
    validate_status,
    validate_title,
)


def find_work_order(orders, order_id):
    """Return the work order with this ID (an int), or None if not found."""
    for order in orders:
        if order["id"] == order_id:
            return order
    return None


def get_work_order(orders, order_id_text):
    """Validate the ID, then find the order. Raises ValueError if missing."""
    order_id = validate_id(order_id_text)
    order = find_work_order(orders, order_id)
    if order is None:
        raise ValueError(f"Work order {order_id} was not found.")
    return order


def add_work_order(orders, order_id_text, title, description="",
                   status="", priority="", due_date=""):
    """Validate everything, then add a new work order to the list."""
    order_id = validate_id(order_id_text)
    if find_work_order(orders, order_id) is not None:
        raise ValueError(f"A work order with ID {order_id} already exists.")

    title = validate_title(title)

    # Blank status/priority means "use the default".
    if status.strip() == "":
        status = "open"
    if priority.strip() == "":
        priority = "medium"

    status = validate_status(status)
    priority = validate_priority(priority)
    due_date = validate_due_date(due_date)

    order = create_work_order(order_id, title, description.strip(),
                              status, priority, due_date)
    orders.append(order)
    return order


def update_work_order(orders, order_id_text, title="", description="",
                      status="", priority="", due_date=""):
    """Update a work order. A blank field keeps the old value."""
    order = get_work_order(orders, order_id_text)

    # Collect the changes first. If any value is invalid,
    # ValueError is raised and the order is left untouched.
    changes = {}
    if title.strip() != "":
        changes["title"] = validate_title(title)
    if description.strip() != "":
        changes["description"] = description.strip()
    if status.strip() != "":
        changes["status"] = validate_status(status)
    if priority.strip() != "":
        changes["priority"] = validate_priority(priority)
    if due_date.strip() != "":
        changes["due_date"] = validate_due_date(due_date)

    order.update(changes)
    return order


def close_work_order(orders, order_id_text):
    """Set the status of a work order to closed."""
    order = get_work_order(orders, order_id_text)
    order["status"] = "closed"
    return order


def filter_by_status(orders, status):
    """Return only the orders with this status."""
    status = validate_status(status)
    matching = []
    for order in orders:
        if order["status"] == status:
            matching.append(order)
    return matching


def filter_by_priority(orders, priority):
    """Return only the orders with this priority."""
    priority = validate_priority(priority)
    matching = []
    for order in orders:
        if order["priority"] == priority:
            matching.append(order)
    return matching
