from collections import defaultdict

data = [int(x) for x in open("input.txt").readlines()]

def part1(data):
    counts = defaultdict(int)
    for c in data:
        counts[c] += 1
    ts = sorted([(v, k) for k, v in counts.items()])

    return ts[-1][1] * ts[-2][1] * ts[-3][1]

def part2(data):
    counts = defaultdict(int)
    for c in data:
        counts[c] += 1
    ts = sorted([(v, k) for k, v in counts.items()])

    return ts[0][1] * ts[1][1] * ts[2][1]

print(part1(data))
print(part2(data))
