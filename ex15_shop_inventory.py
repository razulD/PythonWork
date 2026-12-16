# 15. shop inventory
inventory = {
    "cola": {"price": 10000, "qty": 24},
    "pepsi": {"price": 9500, "qty": 0},
    "suv": {"price": 2000, "qty": 150}
}

def sell(item, amount):
    if item not in inventory:
        print(item, "not found")
        return
    if inventory[item]["qty"] < amount:
        print("Cannot sell", amount, item, "- only", inventory[item]["qty"], "left")
    else:
        inventory[item]["qty"] -= amount
        print("Sold", amount, item)

def restock(item, amount):
    if item in inventory:
        inventory[item]["qty"] += amount
        print("Restocked", item, "+" + str(amount))

def show_inventory():
    print("--- INVENTORY ---")
    total_val = 0
    for name, info in inventory.items():
        if info["qty"] == 0:
            print(name + ": OUT OF STOCK")
        else:
            val = info["qty"] * info["price"]
            total_val += val
            print(f"{name}: {info['qty']} pcs x {info['price']} = {val}")
    print("Total value:", total_val, "so'm")

sell("cola", 2)
sell("pepsi", 5)
restock("pepsi", 12)
show_inventory()
