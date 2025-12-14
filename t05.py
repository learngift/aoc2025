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

def isPresent(ranges, num):
    gauche = 0
    droite = len(ranges) - 1

    while gauche <= droite:
        mid = (gauche + droite) // 2
        a, b = ranges[mid]

        if num < a:
            droite = mid - 1
        elif num > b:
            gauche = mid + 1
        else:
            # a <= num <= b : found !
            return True
    return False

with open("t05", "r", encoding="utf-8") as f:
    ranges = []
    for line in f:
        if line == "\n":
            break
        else:
            a, b = line.rstrip().split('-')
            ranges.append( (int(a), int(b)) )
    ranges = melt(ranges)
    res = 0
    for line in f:
        if isPresent(ranges, int(line.rstrip())):
            res += 1

print(res)