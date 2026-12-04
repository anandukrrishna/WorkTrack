
import json
import os

# File location where work orders will be stored
FILE_PATH = "data/work_orders.json"


# Save work orders into the JSON file
def save_work_orders(work_orders):

    # Create the data folder if it does not exist
    os.makedirs("data", exist_ok=True)

    # Open the file in write mode
    with open(FILE_PATH, "w") as file:

        # Convert Python data into JSON and save it
        json.dump(work_orders, file, indent=4)


# Load work orders from the JSON file
def load_work_orders():

    try:
        # Open the file in read mode
        with open(FILE_PATH, "r") as file:

            # Read JSON data and convert it into Python data
            work_orders = json.load(file)

            return work_orders

    except FileNotFoundError:
        # If the file does not exist, return an empty list
        return []
