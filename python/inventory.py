inventory = {
    "Laptop": {"quantity": 5, "price": 50000},
    "Mouse": {"quantity": 0, "price": 500},
    "Keyboard": {"quantity": 10, "price": 1000},
    "Monitor": {"quantity": 3, "price": 12000},
    "Printer": {"quantity": 0, "price": 8000}
}

available = set()
out_of_stock = set()

total_value = 0

for product, details in inventory.items():

    quantity = details["quantity"]
    price = details["price"]

    if quantity > 0:
        available.add(product)
    else:
        out_of_stock.add(product)

    total_value += quantity * price

print("Available Products:", available)

print("Out of Stock Products:", out_of_stock)

print("Total Inventory Value: ₹", total_value)