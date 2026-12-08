import numpy as np
from collections import defaultdict

data = open("input.txt").read().split("\n")

def part1(data):
    ats = {}
    froms = {}
    betweens = {}
    for l in data:
        if " is at " in l:
            node, location = l.split(" is at ")
            x, y = location.split(",")
            ats[node] = (int(x),int(y))
        elif " from " in l:
            node, rest = l.split(" is ")
            offset, source = rest.split(" from ")
            x, y = offset.split(",")
            froms[node] = (source, (int(x), int(y)))
        elif " is between " in l:
            node, rest = l.split(" is between ")
            sources = rest.split(" and ")
            betweens[node] = sources

    while froms or betweens:
        # print(ats)
        # print(froms)
        # print(betweens)
        # print()
        found = False
        for (node, (source, (dx, dy))) in list(froms.items()):
            if source in ats:
                x, y = ats[source]
                ats[node] = (x + dx, y + dy)
                del froms[node]
                found = True
        for (node, (a, b)) in list(betweens.items()):
            if a in ats and b in ats:
                x1, y1 = ats[a]
                x2, y2 = ats[b]
                ats[node] = ((x1 + x2) // 2, (y1 + y2) // 2)
                del betweens[node]
                found = True
        if not found:
            break
    return ",".join([str(i) for i in ats["SHOVEL"]])
        


def part2(data):
    ats = {}
    froms = defaultdict(list)
    betweens = defaultdict(list)
    for l in data:
        if " is at " in l:
            node, location = l.split(" is at ")
            x, y = location.split(",")
            ats[node] = (int(x),int(y))
        elif " from " in l:
            node, rest = l.split(" is ")
            offset, source = rest.split(" from ")
            x, y = offset.split(",")
            froms[node].append((source, (int(x), int(y))))
        elif " is between " in l:
            node, rest = l.split(" is between ")
            sources = rest.split(" and ")
            betweens[node].append(sources)

    nodes = set(ats.keys()) | set(froms.keys()) | set(betweens.keys())
    for vs in froms.values():
        nodes |= {v[0] for v in vs}
    for vs in betweens.values():
        for sources in vs:
            nodes |= set(sources)

    nodes = {n: i for (i, n) in enumerate(nodes)}

    xcoefficients = []
    ycoefficients = []
    xvalues = []
    yvalues = []

    for node, (x, y) in ats.items():
        index = nodes[node]
        xs = [0] * len(nodes)
        ys = [0] * len(nodes)
        xs[index] = 1
        ys[index] = 1
        xcoefficients.append(xs)
        ycoefficients.append(ys)
        xvalues.append(x)
        yvalues.append(y)

    for node, vs in froms.items():
        for (source, (x,y)) in vs:
            node_index = nodes[node]
            source_index = nodes[source]
            xs = [0] * len(nodes)
            ys = [0] * len(nodes)
            xs[node_index] = 1
            xs[source_index] = -1
            ys[node_index] = 1
            ys[source_index] = -1
            xcoefficients.append(xs)
            ycoefficients.append(ys)
            xvalues.append(x)
            yvalues.append(y)

    for node, vs in betweens.items():
        for (source1, source2) in vs:
            node_index = nodes[node]
            source1_index = nodes[source1]
            source2_index = nodes[source2]
            xs = [0] * len(nodes)
            ys = [0] * len(nodes)
            xs[node_index] = 2
            xs[source1_index] = -1
            xs[source2_index] = -1
            ys[node_index] = 2
            ys[source1_index] = -1
            ys[source2_index] = -1
            xcoefficients.append(xs)
            ycoefficients.append(ys)
            xvalues.append(0)
            yvalues.append(0)

    Ax = np.array(xcoefficients)
    bx = np.array(xvalues)
    Ay = np.array(ycoefficients)
    by = np.array(yvalues)

    x, residuals, rank, s = np.linalg.lstsq(Ax, bx, rcond=None)
    y, residuals, rank, s = np.linalg.lstsq(Ay, by, rcond=None)
    return ",".join([str(round(x[nodes["X"]])), str(round(y[nodes["X"]]))]) 
    

print(part1(data))
print(part2(data))
