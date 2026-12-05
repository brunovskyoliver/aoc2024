filename = "/Users/oliver/Documents/Programming/SEMINAR_INF/aoc2024/day4/day4.in"
lines = []
with open(filename) as file:
    while line := file.readline():
        lines.append(line.rstrip())

sum = 0



def smallones(l):
    """Get diagonals going from top-left to bottom-right"""
    diagonals = []
    # Top-left to bottom-right
    for i in range(-len(l)+1, len(l[0])):
        diagonal = []
        x = max(0, -i)
        y = max(0, i + x)
        while x < len(l) and y < len(l[0]):
            diagonal.append(l[x][y])
            x += 1
            y += 1
        diagonals.append("".join(diagonal))
    return diagonals

def bigones(l):
    """Get diagonals going from bottom-left to top-right"""
    diagonals = []
    # Bottom-left to top-right
    for i in range(len(l)+len(l[0])):
        diagonal = []
        x = max(0, i - (len(l[0]) - 1))
        y = max(0, i - x)
        while x < len(l) and y < len(l[0]):
            diagonal.append(l[x][y])
            x += 1
            y -= 1
        diagonals.append("".join(diagonal))
    return diagonals

diagonals = smallones(lines) + bigones(lines)

vertical = []
for i in range(len(lines[0])):
    vertical.append([])
for i in range(len(lines)):
    for j in range(len(lines[i])):
        vertical[j].append(lines[i][j])
vertical = ["".join(col) for col in vertical]

for i in range(len(lines)):
    sum += lines[i].count("XMAS")
    sum += lines[i].count("SAMX")

for i in range(len(diagonals)):
    sum += diagonals[i].count("XMAS")
    sum += diagonals[i].count("SAMX")

for i in range(len(vertical)):
    sum += vertical[i].count("XMAS")
    sum += vertical[i].count("SAMX")

print(sum)
