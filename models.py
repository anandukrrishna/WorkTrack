def create_work_order(order_id, title, status = "open", priority = "medium"):
    work_order = {
        "id": order_id,
        "title": title,
        "status": status,
        "priority": priority,
    }

    return work_order
