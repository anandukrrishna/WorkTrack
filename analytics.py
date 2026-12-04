
# Calculate total number of work orders
def get_total_orders(work_orders):
    return len(work_orders)


# Count open work orders
def get_open_orders(work_orders):
    count = 0

    for order in work_orders:
        if order["status"] == "open":
            count += 1

    return count


# Count in-progress work orders
def get_in_progress_orders(work_orders):
    count = 0

    for order in work_orders:
        if order["status"] == "in_progress":
            count += 1

    return count


# Count closed work orders
def get_closed_orders(work_orders):
    count = 0

    for order in work_orders:
        if order["status"] == "closed":
            count += 1

    return count


# Count high-priority work orders
def get_high_priority_orders(work_orders):
    count = 0

    for order in work_orders:
        if order["priority"] == "high":
            count += 1

    return count


# Display all analytics
def show_analytics(work_orders):

    print("\n========== WORKTRACK ANALYTICS ==========")

    print("Total Work Orders:", get_total_orders(work_orders))
    print("Open:", get_open_orders(work_orders))
    print("In Progress:", get_in_progress_orders(work_orders))
    print("Closed:", get_closed_orders(work_orders))
    print("High Priority:", get_high_priority_orders(work_orders))

    print("=========================================")
