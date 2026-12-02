file = open("2026/day2/day2input.txt", "r")
robotProgramm = ""
for line in file:
    robotProgramm = line.strip()

#The waypoints appear in a repeating pattern of six colors:
#red (r), orange (o), yellow (y), green (g), blue (b), and violet (v). The robot starts at a red waypoint.
# red, orange, yellow, green, blue, violet
waypointOrder = "roygbv"
currentPosition = "r"

def countingDistance(cPos, nPos):
    dist = 1
    cPosInt = waypointOrder.index(cPos)
    while True:
        if waypointOrder[(cPosInt+dist)%6] == nPos:
            print(cPos, nPos, dist)
            return dist
        dist += 1


part1 = 0
for pos in range(len(robotProgramm)):
    nextPosition = robotProgramm[pos]

    #same color
    if nextPosition == currentPosition:
        part1 += 6

    else:
        part1 += countingDistance(currentPosition, nextPosition)

    #update Current Position
    currentPosition = nextPosition

#part2
part2 = 0
#manipulated longed Waypoint Order
mlwOrder = "rvbgyo"
#manipulated longest roboter Programm
mlrProgram = ''.join(sorted(robotProgramm, key=lambda word: [mlwOrder.index(word)]))
currentPosition = "r"

for pos in range(len(robotProgramm)):
    nextPosition = mlrProgram[pos]

    #same color
    if nextPosition == currentPosition:
        part2 += 6

    else:
        part2 += countingDistance(currentPosition, nextPosition)

    #update Current Position
    currentPosition = nextPosition

print(part1)
print(part2)