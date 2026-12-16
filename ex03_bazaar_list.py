products = ["potatoes", "chicken", "buckwheat", "non", "grapes"]
prices = [9000, 48000, 16000, 5000, 19000]

total = 0
max_price = prices[0]
max_product = products[0]
cheap = []

for i in range(len(products)):
    print(f"{products[i]} - {prices[i]}")
    total += prices[i]
    if prices[i] > max_price:
        max_price = prices[i]
        max_product = products[i]
    if prices[i] < 20000:
        cheap.append(products[i])

print(f"Total: {total} so'm")
print(f"Most expensive: {max_product}")
print(f"Under 20000: {', '.join(cheap)}")
