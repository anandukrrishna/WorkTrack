"""main.py - the WorkTrack menu. Run it with:  python main.py"""

from analytics import show_analytics
from operations import (
    add_work_order,
    close_work_order,
    filter_by_priority,
    filter_by_status,
    get_work_order,
    update_work_order,
)
from storage import load_work_orders, save_work_orders


def show_menu():
    print("\n===== WorkTrack =====")
    print("1. Create work order")
    print("2. List work orders")
    print("3. Update work order")
    print("4. Filter work orders")
    print("5. Close work order")
    print("6. Analytics")
    print("0. Exit")


def print_orders(orders):
    """Print a list of work orders, or a message if the list is empty."""
    if len(orders) == 0:
        print("No work orders found.")
        return
    for order in orders:
        due = order["due_date"] if order["due_date"] != "" else "not set"
        print(f"\n[{order['id']}] {order['title']}")
        print(f"    Status: {order['status']} | Priority: {order['priority']} | Due: {due}")
        if order["description"] != "":
            print(f"    Description: {order['description']}")


def create_order_menu(orders):
    print("\n--- Create Work Order ---")
    order_id = input("ID (for example 101): ")
    title = input("Title: ")
    description = input("Description (optional): ")
    status = input("Status - open/in_progress/closed (Enter = open): ")
    priority = input("Priority - low/medium/high (Enter = medium): ")
    due_date = input("Due date YYYY-MM-DD (optional): ")

    try:
        order = add_work_order(orders, order_id, title, description,
                               status, priority, due_date)
    except ValueError as error:
        print("Error:", error)
        return

    if save_work_orders(orders):
        print(f"Success: work order {order['id']} created.")


def update_order_menu(orders):
    print("\n--- Update Work Order ---")
    order_id = input("ID of the work order to update: ")
    try:
        order = get_work_order(orders, order_id)
    except ValueError as error:
        print("Error:", error)
        return

    print("Current details:")
    print_orders([order])
    print("\nPress Enter to keep the current value.")
    title = input("New title: ")
    description = input("New description: ")
    status = input("New status (open/in_progress/closed): ")
    priority = input("New priority (low/medium/high): ")
    due_date = input("New due date (YYYY-MM-DD): ")

    try:
        update_work_order(orders, order_id, title, description,
                          status, priority, due_date)
    except ValueError as error:
        print("Error:", error)
        return

    if save_work_orders(orders):
        print(f"Success: work order {order['id']} updated.")


def filter_menu(orders):
    print("\n--- Filter Work Orders ---")
    print("1. By status")
    print("2. By priority")
    choice = input("Choose 1 or 2: ").strip()

    try:
        if choice == "1":
            value = input("Status (open/in_progress/closed): ")
            matching = filter_by_status(orders, value)
        elif choice == "2":
            value = input("Priority (low/medium/high): ")
            matching = filter_by_priority(orders, value)
        else:
            print("Error: please choose 1 or 2.")
            return
    except ValueError as error:
        print("Error:", error)
        return

    print_orders(matching)


def close_order_menu(orders):
    print("\n--- Close Work Order ---")
    order_id = input("ID of the work order to close: ")
    try:
        order = close_work_order(orders, order_id)
    except ValueError as error:
        print("Error:", error)
        return

    if save_work_orders(orders):
        print(f"Success: work order {order['id']} is now closed.")


def main():
    try:
        orders = load_work_orders()
    except (ValueError, OSError) as error:
        print("Error: could not load work orders.", error)
        print("Please fix or delete data/work_orders.json and try again.")
        return

    print("Welcome to WorkTrack!")
    try:
        while True:
            show_menu()
            choice = input("Choose an option: ").strip()

            if choice == "1":
                create_order_menu(orders)
            elif choice == "2":
                print_orders(orders)
            elif choice == "3":
                update_order_menu(orders)
            elif choice == "4":
                filter_menu(orders)
            elif choice == "5":
                close_order_menu(orders)
            elif choice == "6":
                show_analytics(orders)
            elif choice == "0":
                print("Goodbye!")
                break
            else:
                print("Invalid choice. Please enter a number from the menu.")
    except (KeyboardInterrupt, EOFError):
        print("\nGoodbye!")


if __name__ == "__main__":
    main()
