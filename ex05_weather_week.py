temps = [-3, 2, 6, 4, -1, 0, 8]

warmest = temps[0]
coldest = temps[0]
warmest_day = 1
coldest_day = 1
below_zero = 0
above_zero = []

for day, t in enumerate(temps, start=1):
    if t > warmest:
        warmest = t
        warmest_day = day
    if t < coldest:
        coldest = t
        coldest_day = day
    if t < 0:
        below_zero += 1
    elif t > 0:
        above_zero.append(t)

print(f"Warmest: day {warmest_day} ({warmest}°C), Coldest: day {coldest_day} ({coldest}°C)")
print(f"Days below zero: {below_zero}")
print(f"Above zero: {above_zero}")
