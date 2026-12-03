# storage.py
# Save and load the equipment to a CSV file
import csv
import os

from model import item_from_csv_row

DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "equipment.csv")
HEADER = ["type", "item_id", "name", "extra", "borrower", "collected_date"]


def save_items(items, filename=DATA_FILE):
    """Write every item to a CSV file. Return True if it worked."""
    try:
        with open(filename, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(HEADER)
            for item_id in sorted(items):
                writer.writerow(items[item_id].to_csv_row())
    except OSError as error:
        print(f"Could not save data: {error}")
        return False
    return True


def load_items(filename=DATA_FILE):
    """Read items from the CSV file and return them as a dictionary."""
    items = {}
    if not os.path.exists(filename):
        return items
    try:
        with open(filename, newline="", encoding="utf-8") as file:
            reader = csv.reader(file)
            next(reader, None) #skip the header row
            for number, row in enumerate(reader, start=2):
                if not row:
                    continue
                try:
                    item = item_from_csv_row(row)
                    items[item.get_item_id()] = item
                except ValueError as error:
                    print(f"Skipped line {number} of the data file: {error}")
    except OSError as error:
        print(f"Could not read data file: {error}")
    return items
