def create_work_order(order_id, title, status="open", priority="medium"):

    # validate work order-id
    if not isinstance(order_id, int) or isinstance(order_id, bool) or order_id <= 0:
        raise ValueError("order-id must be a positive integer")

    # validate title
    if not isinstance(title, str) or not title.strip():
        raise ValueError("title cannot be empty")

    # Validate status
    allowed_statuses = ["open", "in_progress", "closed"]

    if status not in allowed_statuses:
        raise ValueError("invalid status")

    # validate priority
    allowed_priorities = ["low", "medium", "high"]

    if priority not in allowed_priorities:
        raise ValueError("invalid priority")

    # Create work-order dict
    work_order = {
        "id": order_id,
        "title": title.strip(),
        "status": status,
        "priority": priority,
    }

    #  Return dict
    return work_order
