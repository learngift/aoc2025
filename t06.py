from math import prod

with open("t06", "r", encoding="utf-8") as f:
    lines = f.readlines()
ops = lines.pop()
lines = [line.strip().split() for line in lines]
res = []
for i, op in enumerate(ops.strip().split()):
    if op == '+':
        res.append(sum(int(l[i]) for l in lines))
    elif op == '*':
        res.append(prod(int(l[i]) for l in lines))
    else:
        raise ValueError(f"Unknown operation: {op}")
print (res)
print(sum(res))

