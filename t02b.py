
from math import floor, ceil

def load_pairs():
    with open("t02", "r", encoding="utf-8") as f:
        line = f.read().strip()
    for part in line.split(","):
        a, b = part.split("-")
        yield int(a), int(b)

def intersection(a1, b1, a2, b2):
    start = max(a1, a2)
    end = min(b1, b2)
    return None if start > end else (start, end)

res = 0
s = set()
for a, b in load_pairs():
    # nb repetition
    for r in range(2, 10):
        # length
        for l in range(1, 11):
            # search multiples of 1_001 between 100_100..999_999 for 2 repetitions of 3 digits
            # or multiples of 1_01_01 between 10_10_10..99_99_99 for 3 repetitions of 2 digits
            bb = int('9' * (r * l))
            aa = int(('1' + '0' * (l - 1)) * r)
            if aa > b:
                break
            # print(f'{a}-{b} -> {aa}-{bb}')
            inter = intersection(a, b, aa, bb)
            if inter is not None:
                mul = int( ('1' + '0' * (l-1)) * (r - 1) + '1' )
                lo, hi = inter
                m1 = ceil(lo / mul) * mul
                pm1 = m1
                m2 = floor(hi / mul) * mul
                while m1 <= m2:
                    if m1 not in s:
                        s.add(m1)
                        res += m1
                    m1 += mul
                print(f'{a}-{b} -> {aa}-{bb} -> {lo}-{hi} -> {pm1}-{m2} -> {res}')
