# 12. taxi fare
def calc_fare(km, mins, is_night):
    price = 5000 + 2000 * km + 300 * mins
    if is_night:
        price *= 1.5
    return int(round(price, -2))

rides = [(7, 18, False), (12, 25, True), (3, 9, False)]

for idx, (km, mins, night) in enumerate(rides, start=1):
    label = "night" if night else "day"
    print(f"Ride {idx}: {km} km, {mins} min, {label} -> {calc_fare(km, mins, night)} so'm")
