import pulp  # is it cheating ?

def solve_ilp(target, v):
    n = len(v)
    prob = pulp.LpProblem("aoc", pulp.LpMinimize)
    x = [pulp.LpVariable(f"x{i}", lowBound=0, cat="Integer") for i in range(n)]

    # Fonction objective : minimiser la somme
    prob += pulp.lpSum(x)

    # Contraintes : somme des x[i] * v[i][k] == target[k]
    for k in range(len(v[0])):
        prob += pulp.lpSum(x[i] * v[i][k] for i in range(n)) == target[k]

    # Résolution
    prob.solve()
    
    if pulp.LpStatus[prob.status] == 'Optimal':
        return int(pulp.value(prob.objective))
    else:
        return 1000

def to_array(size, buttons):
    r = [0] * size
    for b in buttons:
        r[int(b)] = 1
    return r

res = 0
with open("t10", "r", encoding="utf-8") as f:
    for line in f:
        buttons = line.rstrip('\n').split()
        buttons.pop(0)
        joltage = [ int(i) for i in buttons.pop()[1:-1].split(',') ]
        v = [ to_array (len(joltage), b[1:-1].split(',')) for b in buttons ]
        res += solve_ilp(joltage, v)

print(res)