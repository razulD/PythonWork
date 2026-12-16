# 13. football table
games = [
    ("Paxtakor", "Navbahor", 2, 1),
    ("Bunyodkor", "Paxtakor", 0, 0),
    ("Navbahor", "Bunyodkor", 3, 2),
]

points = {}
for team1, team2, g1, g2 in games:
    points.setdefault(team1, 0)
    points.setdefault(team2, 0)

    if g1 > g2:
        points[team1] += 3
    elif g2 > g1:
        points[team2] += 3
    else:
        points[team1] += 1
        points[team2] += 1

table = sorted(points.items(), key=lambda item: item[1], reverse=True)

for rank, (team, pts) in enumerate(table, 1):
    word = "pt" if pts == 1 else "pts"
    print(f"{rank}. {team} - {pts} {word}")
