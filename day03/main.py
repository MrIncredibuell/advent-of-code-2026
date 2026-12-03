data = set()
for y, line in enumerate(open("input.txt").readlines()):
    for x, c in enumerate(line):
        if c == "#":
            data.add((x,y))
    WIDTH = len(line)

def part1(data):
    count = 0
    for (x, y) in data:
        for l in range(1, WIDTH - x):
            if all((
                ((x, y) in data),
                ((x + l, y) in data), 
                ((x, y + l) in data),
                ((x +l, y + l) in data),
            )):
                count += 1
    return count

def part2(data):
    found = set()
    ordered = sorted(data)
    for (i, (x1, y1)) in enumerate(ordered):
        for (x2, y2) in ordered[i + 1:]:
            dx = x1 - x2
            dy = y1 - y2
            if ((x2 - dy, y2 + dx) in data) and ((x1 - dy, y1 + dx) in data):
                found.add(tuple(sorted([(x1, y1), (x2, y2), (x2 - dy, y2 + dx), (x1 - dy, y1 + dx)])))
    return len(found)

print(part1(data))
print(part2(data))
