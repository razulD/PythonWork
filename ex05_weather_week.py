# 5. weather week
temps = [-2, 1, 4, 3, -1, 0, 5]

warmest = max(temps)
coldest = min(temps)
below_zero = 0
above_zero = []

for t in temps:
    if t < 0:
        below_zero += 1
    elif t > 0:
        above_zero.append(t)

print(f"Warmest: day {temps.index(warmest) + 1} ({warmest}°C), Coldest: day {temps.index(coldest) + 1} ({coldest}°C)")
print("Days below zero:", below_zero)
print("Above zero:", above_zero)
