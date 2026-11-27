from model import Laptop, ArduinoKit 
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
    if len(items) == 0:
        print("No items available.")
        return
    print("Current items in the system:")
    for item_id in sorted(items):
        items[item_id].display()
        print("-" * 20)

def search_item(items):
    """Ask for an item ID and show that item if it exists."""
    search_id = input("Enter item ID to search: ").strip().upper()
    if search_id in items:
        items[search_id].display()
    else:
        print(f"No item found with ID: {search_id}")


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

def show_menu():
    """Print the menu options."""
    print("\nLab Equipment Loans")
    print("1. Add Equipment")
    print("2. View Equipment")
    print("3. Search Equipment by ID")
    print("4. Update Equipment")
    print("5. Lend Equipment")
    print("6. Return Equipment")
    print("7. Overdue Equipment")
    print("0. Exit")

def main():
    """Run the menu until the user chooses to exit."""
    items = {}
    while True:
        show_menu()
        choice = input("Choose an option (0-7): ").strip()
        if choice == "0":
            print("Exiting the program.")
            break
        elif choice == "1":
            add_items(items)
        elif choice == "2":
            view_items(items)
        elif choice == "3":
            search_item(items)
        elif choice == "4":
            update_item(items)
        elif choice in ("5", "6", "7"):
            print("Coming soon.")
        else:
            print("Invalid choice. Please enter a number from 0 to 7.")

if __name__ == "__main__":
    main()