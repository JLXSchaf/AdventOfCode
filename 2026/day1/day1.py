file = open("2026/day1/day1input.txt", "r")
dailyInput = []
countsInputs = dict()
part1 = 1
part2 = 1

for line in file:
    lineInput = line.strip()
    if lineInput in countsInputs:
        countsInputs[lineInput] = countsInputs.get(lineInput)+1
    else:
        countsInputs[lineInput] = 1
sortedDailyInput = sorted(countsInputs.items(), key=lambda item: item[1], reverse=True)

for i in range(3):
    part1 *= int(sortedDailyInput[i][0])

sortedDailyInput = sorted(countsInputs.items(), key=lambda item: item[1])

for i in range(3):
    part2 *= int(sortedDailyInput[i][0])

print(part1)
print(part2)
print("sd")
