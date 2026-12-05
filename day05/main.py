line = open("input.txt").read().split(" ")
data = [i[1:-1] for i in line]

def handle_press(button: str , state: str):
    if button == "bksp":
        if len(state) == 1:
            return "0"
        return state[:-1]
    elif button == "oct":
        curr = int(state)
        if curr == 0:
            return "0"
        converted = ""
        while curr > 0:
            converted += str(curr % 8)
            curr = curr // 8
        return str(converted[::-1])
    elif len(xs := button.split("->")) == 2:
        a, b = xs
        return "".join([b if c == a else c for c in state])
    elif button[0] == '/':
        return str(int(state) // int(button[1:]))
    elif button[0] == "*":
        return str(int(state) * int(button[1:]))
    else:
        if state == "0":
            return button
        return state + button

def part1(data):
    results = set()
    for b1 in data:
        for b2 in data:
            for b3 in data:
                results.add(int(handle_press(b3, handle_press(b2, handle_press(b1, "0")))))

    return sum(results)

def part2(data):
    to_visit = {("0", b) for b in data}
    results = {}
    while to_visit:
        state, button = to_visit.pop()
        result = handle_press(button, state)
        if len(result) <= 4:
            results[(state, button)] = int(result)
            for b in data:
                if (result, b) not in results:
                    to_visit.add((result, b))
        else:
            results[(state, button)] = int(state)
    return sum(set(results.values()))

print(part1(data))
print(part2(data))
