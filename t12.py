
shapes = []

class Shape:
    def __init__(self, label: int, lines: list[str]):
        self.label = label
        self.lines = lines
        self.cells = self._parse_cells(lines)
        self.area = len(self.cells)

    def _parse_cells(self, lines):
        return [ (x, y) for y, line in enumerate(lines)
            for x, c in enumerate(line.strip()) if c == '#' ]

    def __repr__(self):
        return f"Shape({self.label}, area={self.area})"

def solve(problem_line: str):
    left, right = problem_line.split(':')
    w, h = map(int, left.split('x'))
    counts = list(map(int, right.split()))
    area = w * h
    shape_area = sum(counts[i] * shapes[i].area for i in range(len(counts)))
    if shape_area > area:
        res = "No way"
    elif shape_area < area * 0.8:
        res = f"Probably easy {shape_area/area}"
    else:
        res = f"Maybe {shape_area/area}"
    print (f"{problem_line} {res}")
    return shape_area < area * 0.8

res = 0

with open("t12", "r", encoding="utf-8") as f:
    state = 0 # 0: reading shape label or problems, 1: reading shape lines
    shape_lines = []
    shape_label = None
    for line in f:
        line = line.rstrip('\n')
        if state == 0:
            if line.endswith(':'):
                shape_label = int(line[:-1])
                state = 1
            elif line != "":
                if solve(line): res += 1
        elif line == "":
            shapes.append(Shape(shape_label, shape_lines))
            state = 0
            shape_lines = []
        else:
            shape_lines.append(line)
print (res)