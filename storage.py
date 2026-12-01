# storage.py
# Save and load the equipment to a CSV file
import csv
import os
from datetime import date

from model import Laptop, ArduinoKit

DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "equipment.csv")
FIELDS = ["type", "item_id", "name", "extra", "borrower", "collected_date"]


def save_items(items, filename=DATA_FILE):
    """Write every item to a CSV file. Return True if it worked."""
    try:
        with open(filename, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDS)
            writer.writeheader()
            for item_id in sorted(items):
                item = items[item_id]
                if isinstance(item, Laptop):
                    kind, extra = "Laptop", item.get_ram_gb()
                else:
                    kind, extra = "ArduinoKit", item.get_num_components()
                collected = item.get_collected_date()
                writer.writerow({
                    "type": kind,
                    "item_id": item.get_item_id(),
                    "name": item.get_name(),
                    "extra": extra,
                    "borrower": item.get_borrower(),
                    "collected_date": "" if collected is None else collected.isoformat(),
                })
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
            for number, row in enumerate(csv.DictReader(file), start=2):
                try:
                    item = build_item(row)
                    items[item.get_item_id()] = item
                except (ValueError, KeyError, TypeError) as error:
                    print(f"Skipped line {number} of the data file: {error}")
    except OSError as error:
        print(f"Could not read data file: {error}")
    return items


def build_item(row):
    """Make one item (and its loan, if any) from a CSV row."""
    if row["type"] == "Laptop":
        item = Laptop(row["item_id"], row["name"], row["extra"])
    elif row["type"] == "ArduinoKit":
        item = ArduinoKit(row["item_id"], row["name"], row["extra"])
    else:
        raise ValueError(f"unknown item type '{row['type']}'")
    if row["borrower"]:
        item.lend(row["borrower"], date.fromisoformat(row["collected_date"]))
    return item
