
from datetime import date


# Count total work orders
def get_total_orders(work_orders):
    return len(work_orders)


# Count work orders by status
def get_status_count(work_orders, status):

    count = 0

    for order in work_orders:
        if order["status"] == status:
            count += 1

    return count


# Count work orders by priority
def get_priority_count(work_orders, priority):

    count = 0

    for order in work_orders:
        if order["priority"] == priority:
            count += 1

    return count


# Find overdue work orders
def get_overdue_orders(work_orders):

    overdue_orders = []

    today = date.today().isoformat()

    for order in work_orders:

        due_date = order.get("due_date")

        if due_date and due_date < today and order["status"] != "closed":
            overdue_orders.append(order)

    return overdue_orders


# Find duplicate work order IDs
def get_duplicate_ids(work_orders):

    seen_ids = []
    duplicate_ids = []

    for order in work_orders:

        order_id = order["id"]

        if order_id in seen_ids:
            if order_id not in duplicate_ids:
                duplicate_ids.append(order_id)

        else:
            seen_ids.append(order_id)

    return duplicate_ids


# Display all analytics
def show_analytics(work_orders):

    print("\n========== WORKTRACK ANALYTICS ==========")

    print("Total Work Orders:", get_total_orders(work_orders))

    print("\nSTATUS COUNTS")
    print("Open:", get_status_count(work_orders, "open"))
    print("In Progress:", get_status_count(work_orders, "in_progress"))
    print("Closed:", get_status_count(work_orders, "closed"))

    print("\nPRIORITY COUNTS")
    print("Low:", get_priority_count(work_orders, "low"))
    print("Medium:", get_priority_count(work_orders, "medium"))
    print("High:", get_priority_count(work_orders, "high"))

    print("\nOVERDUE WORK ORDERS")
    overdue_orders = get_overdue_orders(work_orders)

    if overdue_orders:
        for order in overdue_orders:
            print("ID:", order["id"], "| Title:", order["title"])
    else:
        print("No overdue work orders.")

    print("\nDUPLICATE IDs")
    duplicate_ids = get_duplicate_ids(work_orders)

    if duplicate_ids:
        print(duplicate_ids)
    else:
        print("No duplicate IDs found.")

    print("=========================================")
