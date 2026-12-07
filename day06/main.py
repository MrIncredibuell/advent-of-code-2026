from collections import defaultdict
from math import inf

data = defaultdict(set)
for row in open("input.txt").readlines():
    row = row.replace("\n", "")
    source, dests = row.split("-")
    for d in dests.split(","):
        data[source].add(d)
        data[d].add(source)


def bfs(graph, to_visit):
    distances = {}
    while to_visit:
        dist, curr = sorted([(d,n) for (n,d) in to_visit.items()])[0]
        del to_visit[curr]
        distances[curr] = dist
        for neighbor in graph[curr]:
            if neighbor not in distances:
                to_visit[neighbor] = min(dist + 1, to_visit.get(neighbor, inf))
    return distances

def part1(data):
    corners = {n for (n,v) in data.items() if len(v) == 2}
    ds = []
    for c in corners:
        ds.append(bfs(data, {c: 0}))
    for n in data:
        if len({ds[i][n] for i in range(4)}) == 1:
            return n

def fill_in_grid(data, corner, size):
    new_grid = {corner: (0,0)}
    occupied = {(0,0)}
    a, b = data[corner]
    to_visit = {(0,1): {a}, (1,0): {b}}
    while to_visit:
        hit = False
        for (x, y), potentials in list(to_visit.items()):
            potentials -= set(new_grid.keys())
            to_visit[(x,y)] = potentials
            if len(potentials) == 1:
                hit = True
                del to_visit[(x,y)]
                actual = potentials.pop()
                new_grid[actual] = (x,y)

                occupied.add((x,y))
                potential_neighbors = {n for n in data[actual] if n not in new_grid}
                for (a,b) in ((x+1, y), (x-1, y), (x, y+1), (x, y-1)):
                    if a < 0 or b < 0 or a > size or b > size or (a,b) in occupied:
                        continue
                    if (a,b) in to_visit:
                        to_visit[(a,b)] = to_visit[(a,b)] & potential_neighbors
                    else:
                        to_visit[(a,b)] = potential_neighbors
        if not hit:
            return new_grid
    return new_grid

        

def part2(data):
    corners = {n for (n,v) in data.items() if len(v) == 2}
    # locations = {"1": (11, 20), "2": (10, 22), "3": (12, 20)}
    locations = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}

    for corner in corners:
        ds = bfs(data, {corner: 0})
        size = sorted([ds[c] for c in corners])[1]

    for corner in corners:
        filled = fill_in_grid(data, corner, size)
        flippedx = {k: ((-1 - x) % (size+1), y) for (k, (x,y)) in filled.items()}
        flippedy = {k: (x, (-1 - y) % (size+1)) for (k, (x,y)) in filled.items()}

        for g in (filled, flippedx, flippedy):
            (x1, y1) = g["1"]
            (x2, y2) = locations["1"]
            dx = x2 - x1
            dy = y2 - y1

            for k, (x,y) in list(g.items()):
                g[k] = (x + dx, y + dy)
            if g["1"] == locations["1"] and g["2"] == locations["2"] and  g["3"] == locations["3"]:
                # return g["7"]
                return g["2026"]

    return

print(part1(data))
print(part2(data))
