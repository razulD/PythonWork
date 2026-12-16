# 3. bazaar list
items = ["tomatoes", "beef", "rice", "bread", "apples"]
prices = [12000, 95000, 18000, 4000, 15000]

cheap = []
for i in range(len(items)):
    print(items[i], "-", prices[i])
    if prices[i] < 20000:
        cheap.append(items[i])

max_price = max(prices)
max_item = items[prices.index(max_price)]

print("Total:", sum(prices), "so'm")
print("Most expensive:", max_item)
print("Under 20000:", ", ".join(cheap))
