#task-1
card = 20000
trip = 3400
trips = ["home-university", "university-bazaar", "bazaar-gym", "gym-home"]
trip_times = 0
spend = 0
for i in trips:
	trip_times += 1
	card -= trip
	spend += trip


for i in trips:
	print(i,":","-",spend,"balance",card)

print(f"End of day.Trips:{trip_times},spent:{spend} so`m")
#task-2
scores = [78, 45, 92, 61, 38, 85, 70]
passed = []
failed =[]
high = 0
sum = 0
for i in scores:
	if i >= 60:
		passed.append(i)
	else:
		failed.append(i)
	if i > high:
		high = i
	sum += i

print(f"Passed: {len(passed)}, Failed: {len(failed)}")
print(f"Highest score: {high}")
print(f"Average: {sum/len(scores)}")




