from validation import (
    validate_order_id,
    validate_priority,
    validate_status,
    validate_title,
)


def create_work_order(order_id, title, status="open", priority="medium"):

    validate_order_id(order_id)
    validate_title(title)
    validate_status(status)
    validate_priority(priority)
    work_order = {
        "id": order_id,
        "title": title.strip(),
        "status": status,
        "priority": priority,
    }

    #  Return dict
    return work_order
