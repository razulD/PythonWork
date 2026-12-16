# 1. bus card
balance = 20000
fare = 3400
trips = ["home-university", "university-bazaar", "bazaar-gym", "gym-home"]
count = 0
spent = 0

for trip in trips:
    if balance < fare:
        print("Not enough money for", trip)
        break
    balance = balance - fare
    spent = spent + fare
    count += 1
    print(trip, "->", -fare, "| left:", balance)

print("End of day. Trips:", count, "spent:", spent, "so'm")
