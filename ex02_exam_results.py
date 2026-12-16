scores = [84, 52, 95, 63, 41, 88, 73]
passed = 0
failed = 0
highest = scores[0]
total = 0

for s in scores:
    total += s
    if s > highest:
        highest = s
    if s >= 60:
        passed += 1
    else:
        failed += 1

print(f"Passed: {passed}, Failed: {failed}")
print(f"Highest score: {highest}")
print(f"Average: {round(total / len(scores), 1)}")
