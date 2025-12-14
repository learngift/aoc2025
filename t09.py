a = []
max_area = 0

def calc_area(p1, p2):
    return (1+abs(p1[1]-p2[1])) * (1+abs(p1[0]-p2[0]))

with open("t09", "r", encoding="utf-8") as f:
    
    for line in f:
        x, y = map(int, line.rstrip('\n').split(','))
        new_p = (x, y)
        a.append(new_p)
        m = max(calc_area(new_p, p) for p in a)
        max_area = max(max_area, m)

print(max_area)