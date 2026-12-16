balance = 20000
fare = 3400
trips = ["sergeli-university", "university-chorsu", "chorsu-park", "park-sergeli"]
trips_taken = 0
total_spent = 0

for trip in trips:
    if balance < fare:
        print(f"Warning: not enough money for {trip}")
        break
    balance -= fare
    total_spent += fare
    trips_taken += 1
    print(f"{trip}: -{fare}, balance {balance}")

print(f"End of day. Trips: {trips_taken}, spent: {total_spent} so'm")
