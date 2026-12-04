
from analytics import show_analytics

from operations import (
    add_work_order,
    close_work_order,
    filter_work_orders,
    find_work_order,
    list_work_orders,
    update_work_order,
)

from storage import load_work_orders, save_work_orders


# Load previously saved work orders
work_orders = load_work_orders()


# Display the application menu
def show_menu():
    print("\n========== WORKTRACK ==========")
    print("1. Add Work Order")
    print("2. List Work Orders")
    print("3. Find Work Order")
    print("4. Update Work Order")
    print("5. Close Work Order")
    print("6. Filter Work Orders")
    print("7. View Analytics")
    print("8. Exit")
    print("================================")


# Display work orders
def display_orders(orders):

    if not orders:
        print("No work orders found.")
        return

    for order in orders:
        print("\n--------------------")
        print("ID:", order["id"])
        print("Title:", order["title"])
        print("Status:", order["status"])
        print("Priority:", order["priority"])
        print("Due Date:", order.get("due_date") or "Not set")


# Add a new work order
def add_order():

    try:
        order_id = int(input("Enter work order ID: "))
        title = input("Enter title: ")
        priority = input("Enter priority (low/medium/high): ")
        due_date = input("Enter due date (YYYY-MM-DD) or press Enter to skip: ")

        if due_date == "":
            due_date = None

        add_work_order(
            work_orders,
            order_id,
            title,
            priority=priority,
            due_date=due_date
        )

        save_work_orders(work_orders)

        print("Work order added successfully!")

    except ValueError as error:
        print("Error:", error)


# List all work orders
def list_orders():

    orders = list_work_orders(work_orders)
    display_orders(orders)


# Find a work order
def find_order():

    try:
        order_id = int(input("Enter work order ID: "))

        order = find_work_order(work_orders, order_id)

        if order is None:
            print("Work order not found.")
        else:
            display_orders([order])

    except ValueError:
        print("Please enter a valid ID.")


# Update a work order
def update_order():

    try:
        order_id = int(input("Enter work order ID: "))

        print("Leave a field empty to keep its current value.")

        title = input("Enter new title: ")
        status = input("Enter new status: ")
        priority = input("Enter new priority: ")
        due_date = input("Enter new due date (YYYY-MM-DD): ")

        if title == "":
            title = None

        if status == "":
            status = None

        if priority == "":
            priority = None

        if due_date == "":
            due_date = None

        update_work_order(
            work_orders,
            order_id,
            title,
            status,
            priority,
            due_date
        )

        save_work_orders(work_orders)

        print("Work order updated successfully!")

    except ValueError as error:
        print("Error:", error)


# Close a work order
def close_order():

    try:
        order_id = int(input("Enter work order ID: "))

        close_work_order(work_orders, order_id)

        save_work_orders(work_orders)

        print("Work order closed successfully!")

    except ValueError as error:
        print("Error:", error)


# Filter work orders
def filter_orders():

    status = input("Enter status (or press Enter to skip): ")
    priority = input("Enter priority (or press Enter to skip): ")

    if status == "":
        status = None

    if priority == "":
        priority = None

    try:
        orders = filter_work_orders(work_orders, status, priority)
        display_orders(orders)

    except ValueError as error:
        print("Error:", error)


# Display work order analytics
def view_analytics():
    show_analytics(work_orders)


# Main application
def main():

    while True:
        show_menu()

        choice = input("Enter your choice: ")

        if choice == "1":
            add_order()

        elif choice == "2":
            list_orders()

        elif choice == "3":
            find_order()

        elif choice == "4":
            update_order()

        elif choice == "5":
            close_order()

        elif choice == "6":
            filter_orders()

        elif choice == "7":
            view_analytics()

        elif choice == "8":
            print("Thank you for using WorkTrack!")
            break

        else:
            print("Invalid choice. Please select 1 to 8.")


# Start the application
if __name__ == "__main__":
    main()
