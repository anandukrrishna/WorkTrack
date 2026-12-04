"""models.py - creates a work order.

A work order is just a normal Python dictionary.
"""


def create_work_order(order_id, title, description="", status="open",
                      priority="medium", due_date=""):
    """Return a new work order dictionary."""
    return {
        "id": order_id,
        "title": title,
        "description": description,
        "status": status,
        "priority": priority,
        "due_date": due_date,  # "" means no due date
    }
