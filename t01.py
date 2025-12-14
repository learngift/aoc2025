
with open("t01", "r", encoding="utf-8") as f:
    lines = f.readlines()

dial = 50
count = 0
for line in lines:
    dial += int(line[1:]) * (1 if line[0] == "R" else -1)
    dial = (dial + 100) % 100
    if dial == 0:
       count += 1
    print(line, dial)
print(count)