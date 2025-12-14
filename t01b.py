
with open("t01", "r", encoding="utf-8") as f:
    lines = f.readlines()

dial = 50
count = 0
print ('      50    0')
for line in lines:
    pdial = dial
    delta = int(line[1:]) * (1 if line[0] == "R" else -1)

    if delta > 100:
        count += delta // 100
        delta = delta % 100
    elif delta < -100:
        count += (-delta) // 100
        delta = -(-delta % 100)

    dial = (dial + delta + 100) % 100

    if dial == 0:
        count += 1
    elif pdial != 0 and dial < pdial and delta > 0:
        count += 1
    elif pdial != 0 and dial > pdial and delta < 0:
        count += 1

    print(f'{line[:-1]},    {dial},     {count}')
print(count)
# pas élégant : je n'aurais pas du normaliser dial à chaque itération
# mais juste afficher dial % 100
# quand on descend et qu'on quitte 0, il ne faut pas compter un passage à 0
# sinon abs(dial//100 - pdial//100 est plus simple)