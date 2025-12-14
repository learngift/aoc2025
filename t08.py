import heapq

a = [] # x, y, z, group

max_g = 0
h = dict() # group -> list of indices in a

with open("t08", "r", encoding="utf-8") as f:
    
    for line in f:
        x, y, z = map(int, line.rstrip('\n').split(','))
        h[len(a)] = [len(a)]
        a.append((x, y, z, len(a)))

def dist(i, j):
    x1, y1, z1, _ = a[i]
    x2, y2, z2, _ = a[j]
    return (x1 - x2)**2 + (y1 - y2)**2 + (z1 - z2)**2

l = len(a)
d = [0] * l * l
for i in range(l):
    d[i * l + i] = 0
    for j in range(i + 1, len(a)):
        c = dist(i, j)
        d[i * l + j] = c
        d[j * l + i] = 0

indices = heapq.nsmallest(1000, (i for i, v in enumerate(d) if v != 0), key=d.__getitem__)
for indice in indices:
    i = indice // l
    j = indice % l
    print(f'{a[i][0]},{a[i][1]},{a[i][2]} - {a[j][0]},{a[j][1]},{a[j][2]} {d[indice]}' )
    g = a[i][3]
    g2 = a[j][3]
    if g != g2:
      for idx in h[g2]:
          x, y, z, _ = a[idx]
          a[idx] = (x, y, z, g)
          h[g].append(idx)
      del h[g2]

lengths = [len(hg) for hg in h.values()]
lengths.sort(reverse=True)
print(lengths[0:3])
print(h)
print(lengths[0] * lengths[1] * lengths[2])