"""Main entry point for the Restaurant Management System."""

import csv
from models import Bill, Menu, MenuItem, Order


def load_menu_from_csv(menu, filename="restaurant_data.csv"):
    """Load menu items from a CSV file into a Menu instance."""
    try:
        with open(filename, mode="r", encoding="utf-8", newline="") as file:
            reader = csv.DictReader(file)
            for row in reader:
                item = MenuItem(
                    item_id=row["id"].strip(),
                    name=row["name"].strip(),
                    category=row["category"].strip(),
                    price=float(row["price"]),
                )
                menu.add_item(item)
        return True
    except FileNotFoundError:
        print(f"Error: Could not find '{filename}'. Starting with an empty menu.")
        return False
    except (KeyError, ValueError) as exc:
        print(f"Error: Invalid data format in '{filename}' ({exc}).")
        return False


def display_main_menu():
    """Print the available actions for the user."""
    print("\n=== RESTAURANT SYSTEM MENU ===")
    print("1. View full menu")
    print("2. Filter menu by category")
    print("3. Create / add items to a table order")
    print("4. Apply percentage discount to a menu item")
    print("5. Generate and save bill to receipt.txt")
    print("6. Exit")


def handle_add_to_order(menu, current_order):
    """Prompt user for item ID and quantity and add to current_order."""
    menu.display_menu()
    item_id = input("Enter Menu Item ID to add: ").strip()
    found_item = menu.find_item_by_id(item_id)

    if found_item is None:
        print("Item ID not found.")
        return current_order

    try:
        quantity = int(input("Enter quantity: ").strip())
        if quantity <= 0:
            print("Quantity must be greater than 0.")
            return current_order
    except ValueError:
        print("Invalid input. Please enter a whole number for quantity.")
        return current_order

    if current_order is None:
        table_num = input("Enter table number: ").strip() or "1"
        current_order = Order(table_number=table_num)

    current_order.add_to_order(found_item, quantity)
    print(f"Added {quantity} x {found_item.name} to Table {current_order.table_number} order.")
    return current_order


def handle_discount(menu):
    """Apply a percentage discount to a chosen menu item."""
    menu.display_menu()
    item_id = input("Enter Menu Item ID to discount: ").strip()
    found_item = menu.find_item_by_id(item_id)

    if found_item is None:
        print("Item ID not found.")
        return

    try:
        discount_pct = float(input("Enter discount percentage (e.g., 10 for 10%): ").strip())
        if discount_pct < 0 or discount_pct >= 100:
            print("Discount percentage must be between 0 and 99.")
            return
        found_item.apply_discount(discount_pct)
        print(f"Updated item: {found_item.get_details()}")
    except ValueError:
        print("Invalid input. Please enter a numeric discount percentage.")


def handle_billing(current_order):
    """Generate and save a receipt for the active order."""
    if current_order is None or len(current_order.ordered_items) == 0:
        print("No active order with items found. Add items first (Option 3).")
        return None

    current_order.mark_as_completed()
    bill = Bill(order=current_order, tax_rate=0.19)
    receipt_text = bill.generate_receipt_text()
    print("\n" + receipt_text)
    bill.save_receipt_to_file("receipt.txt")
    return None


def main():
    """Run the main interactive loop."""
    restaurant_menu = Menu()
    load_menu_from_csv(restaurant_menu, "restaurant_data.csv")
    current_order = None

    while True:
        display_main_menu()
        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            restaurant_menu.display_menu()
        elif choice == "2":
            category = input("Enter category (e.g., Appetizer, Main Course, Dessert, Beverage): ").strip()
            matches = restaurant_menu.filter_by_category(category)
            if matches:
                print(f"\n--- {category.title()} ---")
                for item in matches:
                    print(item.get_details())
            else:
                print("No items found in that category.")
        elif choice == "3":
            current_order = handle_add_to_order(restaurant_menu, current_order)
        elif choice == "4":
            handle_discount(restaurant_menu)
        elif choice == "5":
            current_order = handle_billing(current_order)
        elif choice == "6":
            print("Exiting Restaurant System. Goodbye!")
            break
        else:
            print("Invalid choice. Please select a number from 1 to 6.")


if __name__ == "__main__":
    main()