with open("t03", "r", encoding="utf-8") as f:
    lines = f.readlines()

res = 0

for line in lines:
    line = line.rstrip()

    a = line.index(max(line[:-1]))
    b = line.index(max(line[a+1:]))
    v = int(line[a] + line[b])
    res += v
    print (v, res)