from validation import (
    validate_due_date,
    validate_order_id,
    validate_priority,
    validate_status,
    validate_title,
)


# Create a new work order
def create_work_order(order_id, title, status="open", priority="medium", due_date=None):

    # Validate all work order details
    validate_order_id(order_id)
    validate_title(title)
    validate_status(status)
    validate_priority(priority)
    validate_due_date(due_date)

    # Store work order details in a dictionary
    work_order = {
        "id": order_id,
        "title": title.strip(),
        "status": status,
        "priority": priority,
        "due_date": due_date,
    }

    return work_order
