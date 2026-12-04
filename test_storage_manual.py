
import os

from storage import save_work_orders, load_work_orders


# Sample work orders for testing
work_orders = [
    {
        "id": 1,
        "title": "Fix login",
        "status": "open",
        "priority": "high"
    },
    {
        "id": 2,
        "title": "Update database",
        "status": "in_progress",
        "priority": "medium"
    }
]


# TEST 1: Save work orders
save_work_orders(work_orders)
print("Save test: Completed")


# TEST 2: Load work orders
loaded_orders = load_work_orders()

print("Loaded work orders:")
print(loaded_orders)


# TEST 3: Check whether saved data matches
if loaded_orders == work_orders:
    print("Data test: Passed")
else:
    print("Data test: Failed")


# TEST 4: Check missing file handling
# WARNING: This deletes the current JSON file.
# Use this only with test data.

os.remove("data/work_orders.json")

loaded_orders = load_work_orders()

if loaded_orders == []:
    print("Missing file test: Passed")
else:
    print("Missing file test: Failed")


# Restore sample data
save_work_orders(work_orders)

print("All storage tests completed!")
