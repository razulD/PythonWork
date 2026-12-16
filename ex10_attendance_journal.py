# 10. attendance
attendance = {
    "Aziza": [1, 1, 0, 1, 1],
    "Bekzod": [1, 0, 0, 1, 0],
    "Kamola": [1, 1, 1, 1, 1]
}
perfect = []

for student, days in attendance.items():
    pct = int(sum(days) / len(days) * 100)
    if pct < 80:
        print(student + ":", str(pct) + "% WARNING")
    else:
        print(student + ":", str(pct) + "%")
    if pct == 100:
        perfect.append(student)

print("Perfect attendance:", ", ".join(perfect))
