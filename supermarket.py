import json
from datetime import datetime

class FileManager:
    @staticmethod
    def load(file_name):
        try:
            with open(file_name, 'r') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return []

    @staticmethod
    def save(file_name, data):
        with open(file_name, 'w') as f:
            json.dump(data, f, indent=4)

class Product:
    def __init__(self, product_id, name, price, stock):
        self.id = product_id
        self.name = name
        self.price = price
        self.stock = stock

    def to_dict(self):
        return {'id': self.id, 'name': self.name, 'price': self.price, 'stock': self.stock}

class Sale:
    def __init__(self, product_id, quantity, total, date=None):
        self.product_id = product_id
        self.quantity = quantity
        self.total = total
        self.date = date or datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def to_dict(self):
        return {'product_id': self.product_id, 'quantity': self.quantity, 'total': self.total, 'date': self.date}

class InventorySystem:
    PRODUCTS_FILE = 'products.json'
    SALES_FILE = 'sales.json'

    def __init__(self):
        self.products = FileManager.load(self.PRODUCTS_FILE)
        self.sales = FileManager.load(self.SALES_FILE)

    def save_all(self):
        FileManager.save(self.PRODUCTS_FILE, self.products)
        FileManager.save(self.SALES_FILE, self.sales)

    def add_product(self):
        product_id = input("Enter product ID: ")
        if any(p['id'] == product_id for p in self.products):
            print("Error: Product ID already exists.")
            return
        name = input("Enter product name: ")
        try:
            price = float(input("Enter price: "))
            stock = int(input("Enter initial stock: "))
        except ValueError:
            print("Invalid input.")
            return
        product = Product(product_id, name, price, stock)
        self.products.append(product.to_dict())
        self.save_all()
        print("Product added.")

    def view_products(self):
        if not self.products:
            print("No products found.")
            return
        print("\nProduct List:")
        for p in self.products:
            print(f"ID: {p['id']}, Name: {p['name']}, Price: {p['price']}, Stock: {p['stock']}")

    def modify_stock(self):
        product_id = input("Enter product ID: ")
        for p in self.products:
            if p['id'] == product_id:
                print(f"Current stock: {p['stock']}")
                action = input("Enter 'a' to add or 's' to set new stock: ").lower()
                try:
                    if action == 'a':
                        delta = int(input("Enter amount to add/subtract: "))
                        p['stock'] += delta
                    elif action == 's':
                        p['stock'] = int(input("Enter new stock: "))
                    else:
                        print("Invalid action.")
                        return
                    if p['stock'] < 0:
                        raise ValueError("Stock cannot be negative")
                    self.save_all()
                    print("Stock updated.")
                    return
                except ValueError as e:
                    print(f"Error: {e}")
                    return
        print("Product not found.")

    def record_sale(self):
        product_id = input("Enter product ID: ")
        for p in self.products:
            if p['id'] == product_id:
                try:
                    qty = int(input("Enter quantity: "))
                    if p['stock'] < qty:
                        print("Error: Not enough stock.")
                        return
                    total = p['price'] * qty
                    p['stock'] -= qty
                    sale = Sale(product_id, qty, total)
                    self.sales.append(sale.to_dict())
                    self.save_all()
                    print("Sale recorded.")
                    return
                except ValueError:
                    print("Invalid input.")
                    return
        print("Product not found.")

    def view_inventory_report(self):
        print("\nInventory Report:")
        for p in self.products:
            print(f"ID: {p['id']}, Name: {p['name']}, Stock: {p['stock']}")

    def view_sales_report(self):
        total_sales = 0
        print("\nSales Report:")
        for s in self.sales:
            print(f"Date: {s['date']}, Product: {s['product_id']}, Qty: {s['quantity']}, Total: ${s['total']:.2f}")
            total_sales += s['total']
        print(f"\nTotal Sales: ${total_sales:.2f}")

    def run(self):
        while True:
            print("\n=== Inventory Management System ===")
            print("1. Add Product")
            print("2. View Products")
            print("3. Modify Stock")
            print("4. Record Sale")
            print("5. Inventory Report")
            print("6. Sales Report")
            print("7. Exit")
            choice = input("Select an option: ")

            if choice == '1':
                self.add_product()
            elif choice == '2':
                self.view_products()
            elif choice == '3':
                self.modify_stock()
            elif choice == '4':
                self.record_sale()
            elif choice == '5':
                self.view_inventory_report()
            elif choice == '6':
                self.view_sales_report()
            elif choice == '7':
                print("Exiting system.")
                break
            else:
                print("Invalid selection.")

if __name__ == "__main__":
    system = InventorySystem()
    system.run()
