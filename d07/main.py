from z3 import Solver, Real, sat
filenames = [
    "input.txt", 
    "sample.txt"
]

AT = " is at "
BETWEEN = " is between "
FROM = " from "
def parse_line(line: str):
    if AT in line:
        label, points = line.split(AT)
        p1, p2 = [int(e) for e in points.split(",")]
        return AT, label, p1, p2 

    if BETWEEN in line:
        label, markers = line.split(BETWEEN)
        return BETWEEN, label, *markers.split(" and ")
    if FROM in line:
        l, rel = line.split(FROM)
        label, points = l.split(" is ")
        p1, p2 = [int(e) for e in points.split(",")] 
        return FROM, label, p1, p2, rel
    assert(False)


def part1(inp):

    # map 
    at_points = {}
    queue = []
    for line in inp.split("\n"):
        p = parse_line(line)

        if p[0] == AT:
            at_points[p[1]] = p[2], p[3]
        else:
            queue.append(p)

    i = 0
    last = len(queue)
    while len(queue) > 0:
        if i >= len(queue):
            if last == len(queue):
                break
            last = len(queue)
            i = 0
        e = queue[i]
        if e[0] == BETWEEN:
            _, label, m1, m2 = e
            if m1 in at_points and m2 in at_points:
                p1x, p1y = at_points[m1]
                p2x, p2y = at_points[m2]
                at_points[label] = ((p1x + p2x) // 2, (p1y + p2y) // 2)
                queue.remove(e)
                continue
        else:
            _, label, p1, p2, rel = e
            if rel in at_points:
                rx, ry = at_points[rel]
                at_points[label] = (rx + p1, ry + p2)
                queue.remove(e)
                continue
        i += 1

    return at_points["SHOVEL"]

def part2(inp, target ="X"):
    solver = Solver()
    variables = {}
    for line in inp.split("\n"):
        p = parse_line(line)
        if p[0] == AT:
            _, label, p1, p2 = p
            if label not in variables:
                variables[label] = (Real(f"{label}_x"), Real(f"{label}_y"))  
            lvx, lvy = variables[label]

            solver.add(lvx == p1, lvy == p2)

        elif p[0] == BETWEEN:
            _, label, m1, m2 = p
            if label not in variables:
                variables[label] = (Real(f"{label}_x"), Real(f"{label}_y"))
            if m1 not in variables:
                variables[m1] = (Real(f"{m1}_x"), Real(f"{m1}_y"))
            if m2 not in variables:
                variables[m2] = (Real(f"{m2}_x"), Real(f"{m2}_y"))

            lvx, lvy = variables[label]
            m1x, m1y = variables[m1]
            m2x, m2y = variables[m2]

            solver.add(lvx == (m1x + m2x) / 2, lvy == (m1y + m2y) / 2)

        else:
            _, label, p1, p2, rel = p
            if label not in variables:
                variables[label] = (Real(f"{label}_x"), Real(f"{label}_y"))
            if rel not in variables:
                variables[rel] = (Real(f"{rel}_x"), Real(f"{rel}_y"))

            lvx, lvy = variables[label]
            rx, ry = variables[rel]

            solver.add(rx + p1 == lvx, ry + p2 == lvy)

    if solver.check() == sat:
        model = solver.model()

        if target in variables:
            Xx, Xy = variables[target]
            return model[Xx], model[Xy]
    else:
        return "Unsat"

for file in filenames:
    with open(file) as f:
        txt = f.read()
        print(file, "p1   : ", part1(txt))
        print(file, "p1[t]:", part2(txt, "SHOVEL"))
        print(file, "p2: ", part2(txt))