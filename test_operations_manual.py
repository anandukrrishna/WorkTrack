
from operations import (
    add_work_order,
    close_work_order,
    filter_work_orders,
    find_work_order,
    list_work_orders,
    update_work_order,
)

work_orders = []

# Add work orders
add_work_order(work_orders, 1, "Fix login", priority="high")
add_work_order(work_orders, 2, "Update database", priority="medium")
add_work_order(work_orders, 3, "Fix payment", priority="high")

print("ALL ORDERS:")
print(list_work_orders(work_orders))

print("\nFIND ORDER:")
print(find_work_order(work_orders, 1))

print("\nUPDATE ORDER:")
print(update_work_order(work_orders, 1, priority="low"))

print("\nCLOSE ORDER:")
print(close_work_order(work_orders, 2))

print("\nFILTER HIGH PRIORITY:")
print(filter_work_orders(work_orders, priority="high"))
