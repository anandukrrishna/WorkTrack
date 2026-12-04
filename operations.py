from models import create_work_order
from validation import validate_priority, validate_status


# Add a new work order
def add_work_order(
    work_orders, order_id, title, status="open", priority="medium", due_date=None
):

    if find_work_order(work_orders, order_id) is not None:
        raise ValueError("Work order ID already exists")

    new_order = create_work_order(order_id, title, status, priority, due_date)

    work_orders.append(new_order)

    return work_orders


# List all work orders
def list_work_orders(work_orders):
    return work_orders


# Find a work order by ID
def find_work_order(work_orders, order_id):

    for order in work_orders:
        if order["id"] == order_id:
            return order

    return None


# Update an existing work order
def update_work_order(
    work_orders, order_id, title=None, status=None, priority=None, due_date=None
):

    order = find_work_order(work_orders, order_id)

    if order is None:
        raise ValueError("Work order not found")

    if title is None:
        title = order["title"]

    if status is None:
        status = order["status"]

    if priority is None:
        priority = order["priority"]

    if due_date is None:
        due_date = order.get("due_date")

    updated_order = create_work_order(order_id, title, status, priority, due_date)

    order.update(updated_order)

    return order


# Close a work order
def close_work_order(work_orders, order_id):

    order = find_work_order(work_orders, order_id)

    if order is None:
        raise ValueError("Work order not found")

    order["status"] = "closed"

    return order


# Filter work orders
def filter_work_orders(work_orders, status=None, priority=None):

    if status is not None:
        validate_status(status)

    if priority is not None:
        validate_priority(priority)

    filtered_orders = []

    for order in work_orders:
        if status is not None and order["status"] != status:
            continue

        if priority is not None and order["priority"] != priority:
            continue

        filtered_orders.append(order)

    return filtered_orders
