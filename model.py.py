from datetime import date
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
        self._itemID = itemID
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
    def __init__(self, itemID, name):
        super().__init__(itemID, name)
laptop1 = Laptop("LAP001", "Dell XPS 13")
laptop2 =Laptop("LAP002", "MacBook Pro")
laptop1.display()
laptop2.display()
class ArduinoKit(LabEquipment):
    def __init__(self, itemID, name):
        super().__init__(itemID, name)
arduino_uno = ArduinoKit("ARD001", "Arduino Uno")
arduino_nano = ArduinoKit("ARD002", "Arduino Nano")
arduino_uno.display()
arduino_nano.display()