test = "vrvbvg"
waypointOrder = "roygbv"
longestOrder = "rvbgyo"
print(''.join(sorted(test, key=lambda word: [longestOrder.index(word)])))