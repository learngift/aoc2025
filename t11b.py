from functools import lru_cache

# Parse: name: child1 child2 ...
edges = {}
with open("t11", "r", encoding="utf-8") as f:
    for line in f:
        name, children = line.rstrip("\n").split(":")
        edges[name] = children.strip().split()

# 'out' peut apparaitre comme enfant sans etre defini en LHS
edges.setdefault("out", [])

def count_paths(start: str, end: str) -> int:
    @lru_cache(None)
    def dp(u: str) -> int:
        if u == end:
            return 1
        if u == "out":          # si on n'a pas atteint end, on est bloque
            return 0
        return sum(dp(v) for v in edges.get(u, []))
    return dp(start)

# Part 2: chemins de svr->out passant par dac et fft
A, B = "fft", "dac"
# détecte l'ordre topologique effectif dans cet input
if count_paths(A, B) == 0:
    A, B = B, A  # donc dac avant fft

result = count_paths("svr", A) * count_paths(A, B) * count_paths(B, "out")
print(result)
