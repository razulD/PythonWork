stock = {
    "cola": {"price": 10000, "qty": 24},
    "pepsi": {"price": 9500, "qty": 0},
    "suv": {"price": 2000, "qty": 150}
}

def sell(name, qty):
    if name not in stock:
        print(f"{name} not found")
        return
    if stock[name]["qty"] < qty:
        print(f"Cannot sell {qty} {name} - only {stock[name]['qty']} left")
    else:
        stock[name]["qty"] -= qty
        print(f"Sold {qty} {name}")

def restock(name, qty):
    if name in stock:
        stock[name]["qty"] += qty
        print(f"Restocked {name} +{qty}")

def report():
    print("--- INVENTORY ---")
    total_val = 0
    for name, info in stock.items():
        if info["qty"] == 0:
            print(f"{name}: OUT OF STOCK")
        else:
            val = info["qty"] * info["price"]
            total_val += val
            print(f"{name}: {info['qty']} pcs x {info['price']} = {val}")
    print(f"Total value: {total_val} so'm")

sell("cola", 2)
sell("pepsi", 5)
restock("pepsi", 12)
report()
