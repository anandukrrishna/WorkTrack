from datetime import datetime


# Check whether the work order ID is valid
def validate_order_id(order_id):

    if not isinstance(order_id, int) or isinstance(order_id, bool) or order_id <= 0:
        raise ValueError("Work order ID must be a positive integer")


# Check whether the title is valid
def validate_title(title):

    if not isinstance(title, str) or not title.strip():
        raise ValueError("Title cannot be empty")


# Check whether the status is valid
def validate_status(status):

    allowed_statuses = ["open", "in_progress", "closed"]

    if status not in allowed_statuses:
        raise ValueError("Invalid status")


# Check whether the priority is valid
def validate_priority(priority):

    allowed_priorities = ["low", "medium", "high"]

    if priority not in allowed_priorities:
        raise ValueError("Invalid priority")


# Check whether the due date is valid
def validate_due_date(due_date):

    # Due date is optional
    if due_date is None or due_date == "":
        return

    try:
        datetime.strptime(due_date, "%Y-%m-%d")

    except ValueError:
        raise ValueError("Due date must be in YYYY-MM-DD format")
