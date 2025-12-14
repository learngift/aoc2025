
# lines[y][x] == '.':

def rec (cur: int, ip: int):
    if cur == pattern: return 0
    res = 1000
    for i in range(ip, len(v)):
        r = rec(cur ^ v[i], i + 1)
        if r < 1000:
            res = min(res, r + 1)
    return res

res = 0
with open("t10", "r", encoding="utf-8") as f:
    for line in f:
        buttons = line.rstrip('\n').split()
        buttons.pop() # remove last
        pattern = int(buttons.pop(0)[1:-1].replace(".", "0").replace("#", "1")[::-1], 2)
        v = [ sum(2**int(i) for i in b[1:-1].split(',')) for b in buttons ]
        #print(line, bin(pattern), ', ', ', '.join(bin(x) for x in v))
        res += rec(0, 0)

print(res)