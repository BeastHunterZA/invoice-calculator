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
    print(f"{name}: {quantity} x R {price:.2f} = R {line_total:.2f}")

vat = subtotal * 0.15
total = subtotal + vat

print(f"Subtotal: R {subtotal:.2f}")
print(f"VAT (15%): R {vat:.2f}")
print(f"Total: R {total:.2f}")
