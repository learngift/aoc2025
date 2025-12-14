
# lines[y][x] == '.':

nodes = {}

class Node:
    def __init__(self, name, children):
        self.name = name
        self.children = children
        self.parents = []

with open("t11", "r", encoding="utf-8") as f:
    for line in f:
        name, children = line.rstrip('\n').split(':')
        node = Node(name, [c for c in children.strip().split()])
        nodes[name] = node

nodes['out'] = Node('out', [])
for node in nodes.values():
    for c in node.children:
        nodes[c].parents.append(node.name)

found = True
while found:
    found = False
    for node in list(nodes.values()):
        if not node.parents and node.name != 'you':
            for c in node.children:
                nodes[c].parents.remove(node.name)
            found = True
            print(f'Removing {node.name} with children {node.children} and parents {node.parents}')
            del nodes[node.name]

def nb_path(name):
    res = 0
    for p in nodes[name].parents:
        if p == 'you':
            res += 1
        else:
            res += nb_path(p)
    return res

print(nb_path('out'))