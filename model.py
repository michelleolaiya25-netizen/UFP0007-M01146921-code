from datetime import date, timedelta
class LabEquipment:
    def lend (self, borrower):
        borrower = str(borrower).strip()
        if borrower == "":
            raise ValueError("Borrower name must not be empty.")
        if self._borrower!= "":
            raise ValueError(f"{self._name} is already lent to {self._borrower}.")
        self._borrower = borrower
        self._collecteddate = date.today()
        self._duedate = date.today() + timedelta(days=self.loan_days())
    def return_item(self):
        if self._borrower == "":
            raise ValueError(f"{self._name} is not currently lent out.")
        self._borrower = ""
        self._collecteddate = None
        self._duedate = None
    def get_item_id(self):
        return self._itemID

    def set_item_id(self, item_id):
        item_id = str(item_id).strip()
        if item_id == "":
            raise ValueError("Item id must not be empty.")
        self._itemID = item_id
    def get_name(self):
        return self._name

    def set_name(self, name):
        name = str(name).strip()
        if name == "":
            raise ValueError("Name must not be empty.")
        self._name = name

    def __init__(self, itemID, name):
        self._itemID = ""
        self.set_item_id(itemID)
        self._name = ""
        self.set_name(name)
        self._borrower = ""
        self._collecteddate = None
        self._duedate = None

    def is_overdue(self):
        if self._duedate is None:
            return False
        return date.today() > self._duedate
    def loan_days(self):
        return 7

    def display(self):
        print(f"Item ID: {self._itemID}")
        print(f"Name: {self._name}")
        print(f"Borrower: {self._borrower}")
        print(f"Collected Date: {self._collecteddate}")
        print(f"Due Date: {self._duedate}")
        print(f"Overdue: {self.is_overdue()}")

class Laptop(LabEquipment):
    def __init__(self, itemID, name, ram_gb):
        super().__init__(itemID, name)
        self._ram_gb = 0
        self.set_ram_gb(ram_gb)
    def get_ram_gb(self):
        return self._ram_gb

    def set_ram_gb(self, ram_gb):
        try:
            ram_gb = int(ram_gb)
        except ValueError:
            raise ValueError("RAM must be a whole number.")
        if ram_gb < 1 or ram_gb > 128:
            raise ValueError("RAM must be between 1 and 128 GB.")
        self._ram_gb = ram_gb
    def loan_days(self):
        return 8
    def display(self):
        super().display()
        print(f"RAM: {self._ram_gb} GB")

laptop1 = Laptop("LAP001", "Dell XPS 13", 16)
laptop2 =Laptop("LAP002", "MacBook Pro", 8)
laptop1.lend("Alice")
laptop1.display()
laptop1.return_item()
laptop2.display()
try:
    laptop1.return_item()
except ValueError as error:
    print(f"laptop returned error: {error}")
try:
    bad1 = Laptop("", "Dell",8)
except ValueError as error:
    print("Error:", error)
try:
    bad2 = Laptop("LAP003", "Test", "abc")
except ValueError as error:
    print("Error:", error)

class ArduinoKit(LabEquipment):
    def __init__(self, itemID, name, num_components):
        super().__init__(itemID, name)
        self._num_components = 0
        self.set_num_components(num_components)
    def get_num_components(self):
        return self._num_components
    def set_num_components(self, num_components):
        try:
            num_components = int(num_components)
        except ValueError:
            raise ValueError("Number of components must be a whole number.")
        if num_components < 1:
            raise ValueError("Number of components must be a positive integer.")
        self._num_components = num_components
    def loan_days(self):
        return 14
    def display(self):
        super().display()
        print(f"Components: {self._num_components}")
arduino_uno = ArduinoKit("ARD001", "Arduino Uno", 30)
arduino_nano = ArduinoKit("ARD002", "Arduino Nano", 45)
arduino_uno.lend("Bob")
arduino_uno.display()
arduino_uno.return_item()
arduino_nano.lend("Charlie")
arduino_nano.display()
arduino_nano.return_item()
try:
    bad3 = ArduinoKit("ARD003", "Test", "many")
except ValueError as error:
    print("Error:", error)