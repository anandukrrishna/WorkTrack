
from models import create_work_order
from validation import validate_priority, validate_status


# 1. Add a new work order
def add_work_order(work_orders, order_id, title, status="open", priority="medium"):

    # Check if ID already exists
    if find_work_order(work_orders, order_id) is not None:
        raise ValueError("Work order ID already exists")

    # Create a new work order
    new_order = create_work_order(order_id, title, status, priority)

    # Add it to the list
    work_orders.append(new_order)

    return work_orders


# 2. List all work orders
def list_work_orders(work_orders):
    return work_orders


# 3. Find a work order using its ID
def find_work_order(work_orders, order_id):

    for order in work_orders:
        if order["id"] == order_id:
            return order

    # Return None if not found
    return None


# 4. Update an existing work order
def update_work_order(work_orders, order_id, title=None, status=None, priority=None):

    # Find the work order
    order = find_work_order(work_orders, order_id)

    if order is None:
        raise ValueError("Work order not found")

    # Keep old values if no new value is provided
    if title is None:
        title = order["title"]

    if status is None:
        status = order["status"]

    if priority is None:
        priority = order["priority"]

    # Create and validate the updated work order
    updated_order = create_work_order(order_id, title, status, priority)

    # Update the existing work order
    order.update(updated_order)

    return order


# 5. Close a work order
def close_work_order(work_orders, order_id):

    # Find the work order
    order = find_work_order(work_orders, order_id)

    if order is None:
        raise ValueError("Work order not found")

    # Change status to closed
    order["status"] = "closed"

    return order


# 6. Filter work orders
def filter_work_orders(work_orders, status=None, priority=None):

    # Validate status if provided
    if status is not None:
        validate_status(status)

    # Validate priority if provided
    if priority is not None:
        validate_priority(priority)

    filtered_orders = []

    # Check every work order
    for order in work_orders:

        # Skip orders that don't match the status
        if status is not None and order["status"] != status:
            continue

        # Skip orders that don't match the priority
        if priority is not None and order["priority"] != priority:
            continue

        # Add matching orders
        filtered_orders.append(order)

    return filtered_orders
