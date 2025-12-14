with open("t04", "r", encoding="utf-8") as f:
    lines = f.readlines()

h = len(lines)
w = len(lines[0].rstrip()) + 1
a = ' ' * (w+1) + ' '.join(line.rstrip() for line in lines) + ' ' * (w+1)
print (w-1, h)

res = 0
d = [-w-1, -w, -w+1, -1, 1, w-1, w, w+1]

def count_rolls(a):
    return sum(1 for c in a if c == '@')

nb_rolls = count_rolls(a)

removed = True
while removed:
    removed = False
    new_a = list(a)
    for i in range (w+1, w+1+h*w):
        if a[i] == '@':
            neigh = sum(1 for di in d if a[i+di] == '@')
            if neigh < 4:
                removed = True
                new_a[i] = '.'
    a = new_a

print (nb_rolls - count_rolls(a))
