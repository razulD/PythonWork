# 9. cafe order
menu = {"osh": 35000, "lagman": 32000, "somsa": 8000, "choy": 3000, "kola": 10000}
order = {"osh": 2, "somsa": 4, "choy": 3}

def print_bill(menu_dict, cart):
    subtotal = 0
    for item, qty in cart.items():
        if item not in menu_dict:
            print("Sorry,", item, "is not on the menu.")
            continue
        cost = menu_dict[item] * qty
        subtotal += cost
        print(f"{item} x{qty} = {cost}")

    service = int(subtotal * 0.1)
    print("Subtotal:", subtotal)
    print("Service 10%:", service)
    print("TOTAL:", subtotal + service, "so'm")

print_bill(menu, order)
