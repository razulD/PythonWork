results = [
    ("Paxtakor", "Navbahor", 2, 1),
    ("Bunyodkor", "Paxtakor", 0, 0),
    ("Navbahor", "Bunyodkor", 3, 2)
]

points = {}
for home, away, g1, g2 in results:
    points.setdefault(home, 0)
    points.setdefault(away, 0)

    if g1 > g2:
        points[home] += 3
    elif g2 > g1:
        points[away] += 3
    else:
        points[home] += 1
        points[away] += 1

table = sorted(points.items(), key=lambda item: item[1], reverse=True)

for rank, (team, pts) in enumerate(table, start=1):
    word = "pt" if pts == 1 else "pts"
    print(f"{rank}. {team} - {pts} {word}")
