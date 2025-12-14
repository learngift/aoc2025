def my_sum(a, b):
    return a + b
def my_prod(a, b):
    return a * b

with open("t06", "r", encoding="utf-8") as f:
    lines = f.readlines()
ops = lines.pop()
res = []
for i, ch in enumerate(ops):
    if ch == '+':
        op = my_sum
        res.append(0)
    elif ch == '*':
        op = my_prod
        res.append(1)
    s = ''.join(l[i] for l in lines).strip()
    if s == '':
        continue
    print(f'{s} {res[-1]} {op(res[-1], int(s))}')
    res[-1] = op(res[-1], int(s))
print (res)
print(sum(res))

