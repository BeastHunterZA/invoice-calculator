items = []

while True:
    name = input("Item Name (or 'done' to finish): ").strip()
    if name.lower() == "done":
        break
    if not name:
        print("The name can't be empty.")
        continue

    while True:
        try:
            price = float(input("Price: R"))
            if 0 <= price < float("inf"):
                break
            print("Please enter a price of 0 or more.")
        except ValueError:
            print("Please enter a number, e.g. 19.99")

    while True:
        try:
            quantity = int(input("Quantity: "))
            if quantity > 0:
                break
            print("Quantity must be more than 0.")
        except ValueError:
            print("Please enter a whole number.")

    items.append((name, quantity, price))

subtotal = 0

print("\n--- INVOICE ---")
for name, quantity, price in items:
    line_total = price * quantity
    subtotal += line_total
    print("{}: {} x R {:.2f} = R {:.2f}".format(name, quantity, price, line_total))

vat = subtotal * 0.15
total = subtotal + vat

print("Subtotal: R {:.2f}".format(subtotal))
print("VAT (15%): R {:.2f}".format(vat))
print("Total: R {:.2f}".format(total))
