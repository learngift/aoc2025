def melt(ranges):
    ranges.sort()
    melted = []
    current_start, current_end = ranges[0]

    for start, end in ranges[1:]:
        if start <= current_end + 1:
            current_end = max(current_end, end)
        else:
            melted.append((current_start, current_end))
            current_start, current_end = start, end

    melted.append((current_start, current_end))
    return melted

with open("t05", "r", encoding="utf-8") as f:
    ranges = []
    for line in f:
        if line == "\n":
            break
        else:
            a, b = line.rstrip().split('-')
            ranges.append( (int(a), int(b)) )
    ranges = melt(ranges)
    res = sum(v[1] - v[0] + 1 for v in ranges)

print(res)