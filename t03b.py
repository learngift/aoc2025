with open("t03", "r", encoding="utf-8") as f:
    lines = f.readlines()

res = 0

for line in lines:
    line = line.rstrip()
    s = ''
    a = -1 # index of last choosen digit
    for it in range(12):
        # substring of line to search the next max digit
        ss = line[a+1:] if it == 11 else line[a+1:-(11-it)]
        a += 1 + ss.index(max(ss))
        s += line[a]
    v = int(s)
    res += v
    print (v, res)