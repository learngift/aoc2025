with open("t04", "r", encoding="utf-8") as f:
    lines = f.readlines()

h = len(lines)
w = len(lines[0].rstrip()) + 1
a = ' ' * (w+1) + ' '.join(line.rstrip() for line in lines) + ' ' * (w+1)
print (w, h, a)

res = 0
d = [-w-1, -w, -w+1, -1, 1, w-1, w, w+1]
for i in range (w+1, w+1+h*w):
    if a[i] == '@':
        neigh = sum(1 for di in d if a[i+di] == '@')
        if neigh < 4:
            res += 1
            x = (i - (w+1)) % w
            y = (i - (w+1)) // w
            lines[y] = lines[y][:x] + str(neigh) + lines[y][x+1:]
for line in lines:
    print (line.rstrip())
print (res)
