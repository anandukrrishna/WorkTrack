import json


def save_work_orders(work_orders):
    with open("data/work_orders.json", "w") as file:
        json.dump(work_orders, file, indent=4)


def load_work_orders():
    try:
        with open("data/work_orders.json", "r") as file:
            return json.load(file)

    except FileNotFoundError:
        return []