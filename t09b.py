from itertools import combinations
from shapely.geometry import Polygon
from shapely.prepared import prep

def area_inclusive(p1, p2):
    return (abs(p1[0] - p2[0]) + 1) * (abs(p1[1] - p2[1]) + 1)

def rect_poly(p1, p2):
    x1, y1 = p1
    x2, y2 = p2
    xmin, xmax = (x1, x2) if x1 <= x2 else (x2, x1)
    ymin, ymax = (y1, y2) if y1 <= y2 else (y2, y1)
    return Polygon([(xmin, ymin), (xmin, ymax), (xmax, ymax), (xmax, ymin)])

# lecture des points
pts = []
with open("t09", "r", encoding="utf-8") as f:
    for line in f:
        x, y = map(int, line.rstrip("\n").split(","))
        pts.append((x, y))

poly = Polygon(pts)          # ordre du fichier = contour
ppoly = prep(poly)           # acc�l�re covers()/contains()

best = 0
for p1, p2 in combinations(pts, 2):
    a = area_inclusive(p1, p2)
    if a <= best:
        continue
    r = rect_poly(p1, p2)
    if ppoly.covers(r):      # rectangle enti�rement dans (bord inclus)
        best = a

print(best)
