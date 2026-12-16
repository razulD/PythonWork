menu = {"osh": 35000, "lagman": 32000, "somsa": 8000, "choy": 3000, "kola": 10000}
order = {"osh": 2, "somsa": 4, "choy": 3}

def bill(menu, order):
    subtotal = 0
    for item, qty in order.items():
        if item not in menu:
            print(f"Sorry, {item} is not on the menu.")
            continue
        cost = menu[item] * qty
        subtotal += cost
        print(f"{item} x{qty} = {cost}")

    service = int(subtotal * 0.1)
    print(f"Subtotal: {subtotal}")
    print(f"Service 10%: {service}")
    print(f"TOTAL: {subtotal + service} so'm")

bill(menu, order)
