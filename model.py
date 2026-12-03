# Classes for Lab Equipment loans program
from datetime import date, timedelta

class LabEquipment:
    """Parent class: an item of lab equipment that students can borrow."""

    def lend(self, borrower, collected_date=None):
        """Lend the item. The collected date is today unless one is given."""
        borrower = str(borrower).strip()
        if borrower == "":
            raise ValueError("Borrower name must not be empty.")
        if self._borrower != "":
            raise ValueError(f"{self._name} is already lent to {self._borrower}.")
        if collected_date is None:
            collected_date = date.today()
        if collected_date > date.today():
            raise ValueError("Collected date cannot be in the future.")
        self._borrower = borrower
        self._collecteddate = collected_date
        self._duedate = collected_date + timedelta(days=self.loan_days())

    def return_item(self):
        """Mark the item as returned."""
        if self._borrower == "":
            raise ValueError(f"{self._name} is not currently lent out.")
        self._borrower = ""
        self._collecteddate = None
        self._duedate = None

    def get_item_id(self):
        """Return the item id."""
        return self._itemID

    def set_item_id(self, item_id):
        """Set the item id. It must not be empty."""
        item_id = str(item_id).strip()
        if item_id == "":
            raise ValueError("Item id must not be empty.")
        self._itemID = item_id

    def get_name(self):
        """Return the item name."""
        return self._name

    def get_borrower(self):
        """Return the borrower's name, or an empty string if not on loan."""
        return self._borrower

    def get_collected_date(self):
        """Return the date the item was collected, or None."""
        return self._collecteddate

    def get_due_date(self):
        """Return the date the item is due back, or None."""
        return self._duedate

    def set_name(self, name):
        """Set the item name. It must not be empty."""
        name = str(name).strip()
        if name == "":
            raise ValueError("Name must not be empty.")
        self._name = name

    def __init__(self, itemID, name):
        """Create an item. The id and name are checked by their setters."""
        self._itemID = ""
        self.set_item_id(itemID)
        self._name = ""
        self.set_name(name)
        self._borrower = ""
        self._collecteddate = None
        self._duedate = None

    def is_overdue(self):
        """Return True if the item is on loan and today is after the due date."""
        if self._duedate is None:
            return False
        return date.today() > self._duedate

    def loan_days(self):
        """Return how many days this kind of item can be borrowed."""
        return 7

    def csv_type(self):
        """Return the type name written to the CSV file."""
        return "LabEquipment"

    def csv_extra(self):
        """Return the extra value (RAM or components) written to the CSV file."""
        return ""

    def to_csv_row(self):
        """Return this item as a list of values for one CSV row."""
        collected = "" if self._collecteddate is None else self._collecteddate.isoformat()
        return [self.csv_type(), self._itemID, self._name,
                self.csv_extra(), self._borrower, collected]

    def display(self):
        """Print the details of the item."""
        print(f"Item ID: {self._itemID}")
        print(f"Name: {self._name}")
        print(f"Borrower: {self._borrower}")
        print(f"Collected Date: {self._collecteddate}")
        print(f"Due Date: {self._duedate}")
        print(f"Overdue: {self.is_overdue()}")


class Laptop(LabEquipment):
    """Child class: a laptop, which can be borrowed for 8 days."""

    def __init__(self, itemID, name, ram_gb):
        """Create a laptop. RAM is checked by its setter."""
        super().__init__(itemID, name)
        self._ram_gb = 0
        self.set_ram_gb(ram_gb)

    def get_ram_gb(self):
        """Return the RAM size in GB."""
        return self._ram_gb

    def set_ram_gb(self, ram_gb):
        """Set the RAM size. It must be a whole number from 1 to 128."""
        try:
            ram_gb = int(ram_gb)
        except ValueError:
            raise ValueError("RAM must be a whole number.")
        if ram_gb < 1 or ram_gb > 128:
            raise ValueError("RAM must be between 1 and 128 GB.")
        self._ram_gb = ram_gb

    def loan_days(self):
        """Override: laptops are lent for 8 days."""
        return 8

    def csv_type(self):
        """Override: laptops are saved as 'Laptop'."""
        return "Laptop"

    def csv_extra(self):
        """Override: the extra value for a laptop is its RAM."""
        return self._ram_gb

    def display(self):
        """Override: also print the RAM."""
        super().display()
        print(f"RAM: {self._ram_gb} GB")


class ArduinoKit(LabEquipment):
    """Child class: an Arduino kit, which can be borrowed for 14 days."""

    def __init__(self, itemID, name, num_components):
        """Create a kit. The component count is checked by its setter."""
        super().__init__(itemID, name)
        self._num_components = 0
        self.set_num_components(num_components)

    def get_num_components(self):
        """Return the number of components in the kit."""
        return self._num_components

    def set_num_components(self, num_components):
        """Set the number of components. It must be a whole number of 1 or more."""
        try:
            num_components = int(num_components)
        except ValueError:
            raise ValueError("Number of components must be a whole number.")
        if num_components < 1:
            raise ValueError("Number of components must be a positive integer.")
        self._num_components = num_components

    def loan_days(self):
        """Override: kits are lent for 14 days."""
        return 14

    def csv_type(self):
        """Override: kits are saved as 'ArduinoKit'."""
        return "ArduinoKit"

    def csv_extra(self):
        """Override: the extra value for a kit is its number of components."""
        return self._num_components

    def display(self):
        """Override: also print the number of components."""
        super().display()
        print(f"Components: {self._num_components}")


def item_from_csv_row(row):
    """Make a Laptop or ArduinoKit (with its loan, if any) from one CSV row."""
    if len(row) != 6:
        raise ValueError("a row needs 6 values")
    kind, item_id, name, extra, borrower, collected = row
    if kind == "Laptop":
        item = Laptop(item_id, name, extra)
    elif kind == "ArduinoKit":
        item = ArduinoKit(item_id, name, extra)
    else:
        raise ValueError(f"unknown item type '{kind}'")
    if borrower:
        item.lend(borrower, date.fromisoformat(collected))
    return item