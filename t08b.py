import heapq

a = [] # x, y, z
g = []

h = dict() # group -> list of indices in a

with open("t08", "r", encoding="utf-8") as f:
    
    for line in f:
        x, y, z = map(int, line.rstrip('\n').split(','))
        l = len(a)
        h[l] = [l]
        g.append(l)
        a.append((x, y, z))

def dist(i, j):
    x1, y1, z1 = a[i]
    x2, y2, z2 = a[j]
    return (x1 - x2)**2 + (y1 - y2)**2 + (z1 - z2)**2

l = len(a)

indices = [(dist(i,j), i, j) for i in range(l) for j in range(i+1, l)]
heapq.heapify(indices)
while True:
    d, i, j = heapq.heappop(indices)
    print(f'{a[i][0]},{a[i][1]},{a[i][2]} - {a[j][0]},{a[j][1]},{a[j][2]} {d}' )
    g1 = g[i]
    g2 = g[j]
    if g1 != g2:
        h[g1] += h[g2]
        for idx in h[g2]:
            g[idx] = g1
        del h[g2]
        if len(h) == 1:
            print(a[i][0] * a[j][0])
            break

