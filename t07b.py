from math import prod

def go(x, y):
    if lines[y][x] == '|':
        return # already explored
    if lines[y][x] == '^':
        if (x, y) in h:
            return
        h.add((x, y))
        if x > 0:
            go(x - 1, y)
        if x < len(lines[0]) - 1:
            go(x + 1, y)
    elif lines[y][x] == '.':
        lines[y][x] = '|'
        if y + 1 < len(lines):
            go(x, y + 1)

with open("t07", "r", encoding="utf-8") as f:
    lines = f.readlines()
ops = lines[0].find('S')
lines = [list(line.rstrip('\n')) for line in lines]
h = set() # all the hitted spliters
go(ops, 1)

print('\n'.join(''.join(line) for line in lines))
# timelines indicate how many ways to reach each |
timelines = [0] * len(lines[0])
timelines[ops] = 1
for line in lines[1:]:
    new_timelines = [0] * len(line)
    for x, ch in enumerate(line):
        if ch == '|':
            new_timelines[x] += timelines[x]
        elif ch == '^':
            if x > 0:
                new_timelines[x - 1] += timelines[x]
            if x < len(line) - 1:
                new_timelines[x + 1] += timelines[x]
    timelines = new_timelines
print(len(h))
print(sum(timelines))