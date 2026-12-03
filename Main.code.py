# Lab Equipment Loans - menu and program functions
from datetime import datetime
from model import Laptop, ArduinoKit 
from storage import load_items, save_items

def generate_id(prefix, items):
    """Return the next free id for a prefix, e.g. LAP001."""
    highest = 0
    for existing_id in items:
        if existing_id.startswith(prefix):
            number_part = existing_id[len(prefix):]
            if number_part.isdigit():
                highest = max(highest, int(number_part))
    return f"{prefix}{highest + 1:03d}"

def add_items(items):
    """Ask the user for a new laptop or Arduino kit and store it."""
    print("Enter item information:")
    print("1. Laptop")
    print("2. Arduino Kit")
    choice=input("Enter your choice (1-2): ").strip()

    try:
        if choice == "1":                                      
            name = input("Enter laptop name: ").strip()
            ram_gb = input("Enter RAM size (GB): ").strip()
            item_id = generate_id("LAP", items)
            new_item = Laptop(item_id, name, ram_gb)
        elif choice == "2":
            name = input("Enter Arduino kit name: ").strip()
            num_components = input("Enter number of components: ").strip()
            item_id = generate_id("ARD", items)
            new_item = ArduinoKit(item_id, name, num_components)

        else:
            print("Invalid choice. Please select 1 or 2.")
            return                                            
    except ValueError as error:
        print(f"Error: {error}") 
        return
    items[item_id] = new_item
    print(f"Item added successfully with ID: {item_id}")

def view_items(items):
    """Show every item in the dictionary."""
    print("Number of items:",len(items))
    if len(items) == 0:
        print("No items available.")
        return
    
    for item_id in sorted(items):
        items[item_id].display()
        print("-"*20)

def search_item(items):
    """Search by itemID or part of the name and show the matches."""
    search_term = input("Enter item ID or name to search: ").strip().upper()
    if not search_term:
        print("Search term cannot be empty.")
        return
    matches = []
    for item_id, item in items.items():
        if search_term in item_id or search_term in item.get_name().upper():
            matches.append(item)
    if matches:
        print("Search results:")
        for item in matches:
            item.display()
            print("-" * 20)
    else:
        print(f"No items found matching: {search_term}")


def update_item(items):
    """Ask for an item ID and update its details through the setters."""
    update_id = input("Enter item ID to update: ").strip().upper()
    if update_id not in items:
        print(f"No item found with ID: {update_id}")
        return

    item = items[update_id]
    new_name = input("Enter new name (leave blank to keep current): ").strip()

    try:
        if isinstance(item, Laptop):
            new_value = input("Enter new RAM size (GB) (leave blank to keep current): ").strip()
            if new_name:
                item.set_name(new_name)
            if new_value:
                item.set_ram_gb(new_value)
        elif isinstance(item, ArduinoKit):
            new_value = input("Enter new number of components (leave blank to keep current): ").strip()
            if new_name:
                item.set_name(new_name)
            if new_value:
                item.set_num_components(new_value)
    except ValueError as error:
        print(f"Error: {error}")
        return
    print("Item updated successfully.")

def save_equipment(items):
    """Save all equipment to the CSV file."""
    if save_items(items):
        print("Equipment saved successfully.")
    else:
        print("Equipment could not be saved.")

def lend_item(items):
    """Ask for an itemID and borrower name, then lend the item."""
    item_id = input("Enter item ID to lend: ").strip().upper()
    if item_id not in items:
        print(f"No item found with ID: {item_id}")
        return
    borrower = input("Enter borrower name: ").strip()
    if not borrower:
        print("Borrower name cannot be empty")
        return
    date_text = input("Enter collected date YYYY-MM-DD (leave blank for today): ").strip()
    
    try:
        if date_text:
            collected_date = datetime.strptime(date_text, "%Y-%m-%d").date()    
            items[item_id].lend(borrower, collected_date)
        else:
            items[item_id].lend(borrower)
    except ValueError as error:
        print(f"Error: {error}")
        return
    print(f"{item_id} lent to {borrower}, due {items[item_id].get_due_date()}.")

def return_item(items):
    """Ask for an itemID and return the item."""
    item_id = input("Enter item ID to return: ").strip().upper()
    if item_id not in items:
        print(f"No item found with ID: {item_id}")
        return
    try:
        items[item_id].return_item()
    except ValueError as error:
        print(f"Error: {error}")
        return
    print(f"{item_id} has been returned.")

def view_loans(items):
    """Display all equipment currently on loan."""
    found = False
    for item in items.values():
        if item.get_borrower() != "":
            found = True

            print(f"ID: {item.get_item_id()}")
            print(f"Name: {item.get_name()}")
            print(f"Borrower: {item.get_borrower()}")
            print(f"Due Date: {item.get_due_date()}")
            print("-" * 20)

    if not found:
        print("No equipment is currently on loan.")

def show_overdue(items):
    """Show all items that are overdue."""
    found_overdue = False
    for item in items.values():
        if item.is_overdue():
            found_overdue = True
            print(f"{item.get_item_id()}: {item.get_name()}")
            print(f"Borrower: {item.get_borrower()}, Due Date: {item.get_due_date()}")
    if not found_overdue:
        print("No overdue items.")

def show_menu():
    """Print the menu options."""
    print("\nLab Equipment Loans")
    print("1. Add Equipment")
    print("2. View Equipment")
    print("3. Search Equipment")
    print("4. Update Equipment")
    print("5. Lend Equipment")
    print("6. Return Equipment")
    print("7. Overdue Equipment")
    print("8. View Current Loans")
    print("9. Save Equipment")
    print("0. Exit")

def main():
    """Run the menu until the user chooses to exit."""
    items = load_items()
    while True:
        show_menu()
        choice = input("Choose an option (0-9): ").strip()
        if choice == "0":
            save_equipment(items)
            print("Exiting the program.")
            break
        elif choice == "1":
            add_items(items)
            save_items(items)
        elif choice == "2":
            view_items(items)
        elif choice == "3":
            search_item(items)
        elif choice == "4":
            update_item(items)
            save_items(items)
        elif choice == "5":
            lend_item(items)
            save_items(items)
        elif choice == "6":
            return_item(items)
            save_items(items)
        elif choice == "7":
            show_overdue(items)
        elif choice == "8":
            view_loans(items)
        elif choice == "9":
            save_equipment(items)
        else:
            print("Invalid choice. Please enter a number from 0 to 9.")

if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nProgram interrupted. Exiting gracefully.")