# 2. exam results
scores = [78, 45, 92, 61, 38, 85, 70]
passed = 0
failed = 0

for s in scores:
    if s >= 60:
        passed += 1
    else:
        failed += 1

print("Passed:", passed, "Failed:", failed)
print("Highest score:", max(scores))
print("Average:", round(sum(scores) / len(scores), 1))
