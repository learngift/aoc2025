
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
for a, b in load_pairs():
    for l in range(1, 11):
        bb = 10**(2 * l) - 1
        aa = (10**(l-1)) * (10**(l) + 1)
        # print(f'{a}-{b} -> {aa}-{bb}')
        inter = intersection(a, b, aa, bb)
        if inter is not None:
            mul = 10**l + 1
            lo, hi = inter
            m1 = ceil(lo / mul) * mul
            m2 = floor(hi / mul) * mul
            n = (m2 - m1) // mul + 1
            res += n * (m1 + m2) // 2
            print(f'{a}-{b} -> {aa}-{bb} -> {lo}-{hi} -> {m1}-{m2} ({n} termes) -> {res}')
