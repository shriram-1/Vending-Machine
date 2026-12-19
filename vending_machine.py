items = {
    "coca cola": {"price": 20, "stock": 15},
    "ice cream": {"price": 15, "stock": 20},
    "chocolate": {"price": 10, "stock": 10},
    "chips": {"price": 5, "stock": 20},
}

total_bill = 0

while True:
    print("\n------------------- Vending Machine -------------------")
    print(f"{'Item':<15} {'Price':<10} {'Qty'}")
    print("-" * 35)
    for name, data in items.items():
        print(f"{name.title():<15} ${data['price']:<9} {data['stock']}")
    print()

    item = input("Select Item: ").strip().lower()

    if item in items:
        qty_input = input("Enter Quantity: ").strip()
        if not qty_input.isdigit() or int(qty_input) <= 0:
            print("Please enter a valid positive number.")
            continue

        qty = int(qty_input)
        stock = items[item]["stock"]

        if qty > stock:
            print(f"Sorry, we only have {stock} in stock.")
        else:
            cost = items[item]["price"] * qty
            total_bill += cost
            items[item]["stock"] -= qty
            print(f"Added {qty} x {item.title()} (${cost})")
    else:
        print("Invalid item. Please choose from the list.")

    choice = input("Do you want to purchase anything else? (yes/no): ").strip().lower()
    if choice != "yes":
        print(f"\nTotal Bill: ${total_bill}")
        print("Thank you for your purchase!")
        break