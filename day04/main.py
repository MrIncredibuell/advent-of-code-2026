from math import inf

data = open("input.txt").readlines()


def match(solution, goal):
    l = len(solution)
    for i, c in enumerate(goal):
        if c != '?' and solution[i % l] != c:
            return False
    return True

def match_shallow(solution, goal):
    return match(solution, goal[:len(solution)])

def solve(part, goal, colors=None):
    colors = colors or [c for c in goal if c != '?']

    # all ? so any single color works
    if not colors:
        return 1

    if part and not match_shallow(part, goal):
        return inf

    if part and match(part, goal):
        return len(part)

    best = inf
    for c in colors:
        best = min(best, solve(part+[c], goal, colors))
    return best


def part1(data):
    total = 0
    for row in data:
        l = solve([], row[:-1])
        total += l
    return total


def is_possible(i, l, goal):
    candidate = '?'
    x = i
    while x < len(goal):
        if (current := goal[x]) != '?':
            if candidate == '?':
                candidate = current
            elif candidate != current:
                return False
        x += l
    return True


def part2(data):
    goal = "".join([r[:-1] for r in data])
    for l in range(len(goal)):
        possible = True
        for i in range(l+1):
            if not is_possible(i, l + 1, goal):
                possible = False
                break
        if possible:
            return l + 1


print(part1(data))
print(part2(data))
