data = open("input.txt").read()
order ="roygbv"

def part1(data):
    l = 0
    if data[0] == "r":
        l += 1
    for c in data:
        while order[l % len(order)] != c:
           l += 1
        l += 1

    return l - 1

def part2(data):
    counts = {c: data.count(c) for c in order}
    d = 0
    prev = 0
    for curr, c in enumerate("rvbgyo"):
        count = counts.get(c, 0)
        if count:
            diff = (prev - curr) % len(order)
            if diff == 0:
                diff += len(order)
            d += diff 
            d += (count - 1) * len(order)
            prev = curr

    return d

print(part1(data))
print(part2(data))
