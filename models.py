class MenuItem:
    """Represents an individual food or drink item on the menu."""

    def __init__(self, item_id, name, category, price):
        self.item_id = str(item_id)
        self.name = name
        self.category = category
        self.price = float(price)

    def update_price(self, new_price):
        """Update the price of the menu item."""
        self.price = float(new_price)

    def get_details(self):
        """Return a formatted string of item details."""
        return f"[{self.item_id}] {self.name} ({self.category}) - €{self.price:.2f}"

    def is_affordable(self, budget):
        """Check whether the item fits within a given budget."""
        return self.price <= float(budget)

    def apply_discount(self, percentage):
        """Apply a percentage discount to the item price."""
        self.price = round(self.price * (1 - float(percentage) / 100), 2)


class Menu:
    """Manages the collection of menu items."""

    def __init__(self):
        self.items = []

    def add_item(self, item):
        """Add a MenuItem instance to the menu."""
        self.items.append(item)

    def display_menu(self):
        """Print all available items on the menu."""
        print("\n--- RESTAURANT MENU ---")
        for item in self.items:
            print(item.get_details())

    def find_item_by_id(self, item_id):
        """Find and return a MenuItem by its ID, or None if not found."""
        for item in self.items:
            if item.item_id == str(item_id):
                return item
        return None

    def filter_by_category(self, category):
        """Return items matching the given category."""
        return [
            item for item in self.items
            if item.category.lower() == category.lower()
        ]


class Order:
    """Manages customer items and status for a table."""

    def __init__(self, table_number):
        self.table_number = table_number
        self.ordered_items = []
        self.status = "Pending"

    def add_to_order(self, item, quantity=1):
        """Add a MenuItem to the order a given number of times."""
        for _ in range(int(quantity)):
            self.ordered_items.append(item)

    def calculate_subtotal(self):
        """Calculate the subtotal of all ordered items."""
        return round(sum(item.price for item in self.ordered_items), 2)

    def mark_as_completed(self):
        """Mark the order as completed."""
        self.status = "Completed"

    def get_order_summary(self):
        """Return a formatted summary of the current order."""
        summary = f"\nTable {self.table_number} Order ({self.status}):\n"
        for item in self.ordered_items:
            summary += f"  - {item.name}: €{item.price:.2f}\n"
        return summary


class Bill:
    """Calculates taxes/totals and saves receipts to a file."""

    def __init__(self, order, tax_rate=0.19):
        self.order = order
        self.tax_rate = float(tax_rate)


    def calculate_tax(self, subtotal):
        """Calculate tax on the given subtotal."""
        return round(subtotal * self.tax_rate, 2)

    def calculate_grand_total(self):
        """Calculate subtotal plus tax."""
        subtotal = self.order.calculate_subtotal()
        tax = self.calculate_tax(subtotal)
        return round(subtotal + tax, 2)

    def generate_receipt_text(self):
        """Build and return the formatted receipt string."""
        subtotal = self.order.calculate_subtotal()
        tax = self.calculate_tax(subtotal)
        total = self.calculate_grand_total()

        lines = [
            "=" * 34,
            "        RESTAURANT RECEIPT",
            f"          Table: {self.order.table_number}",
            "=" * 34,
        ]
        for item in self.order.ordered_items:
            lines.append(f"{item.name:<24} €{item.price:>6.2f}")
        lines.extend([
            "-" * 34,
            f"{'Subtotal:':<24} €{subtotal:>6.2f}",
            f"{f'Tax ({int(self.tax_rate * 100)}%):':<24} €{tax:>6.2f}",
            f"{'Grand Total:':<24} €{total:>6.2f}",
            "=" * 34,
        ])
        return "\n".join(lines) + "\n"

    def save_receipt_to_file(self, filename="receipt.txt"):
        """Write the receipt text to a file."""
        with open(filename, "w", encoding="utf-8") as file:
            file.write(self.generate_receipt_text())
        print(f"Receipt saved to {filename}.")