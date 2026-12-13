import math
filenames = [
    "sample.txt",
    "input.txt", 
]

def p1(inp):
    conns = {}

    for line in inp.split("\n"):
        l, r = line.split("-")
        rs = r.split(",")

        for e in rs:
            if e not in conns:
                conns[e] = []
        if l not in conns:
            conns[l] = []
        if l in conns:
            for e in rs:
                conns[l].append(e)
                conns[e].append(l)

    size = len(conns)
    size = int(math.sqrt(size))

    # find corners
    corners = []
    for e in conns:
        if len(conns[e]) == 2:
            corners.append(e)
    explored = set()
    to_explore = set(corners)
    last = set() 
    for step in range(size - 1):
        for e in to_explore:
            for conn in conns[e]:
                if conn not in explored:
                    last.add(conn)
        explored = explored | to_explore
        to_explore = last
        last = set()
    return set(conns.keys()) - explored
def p2(inp):
    conns = {}
    for line in inp.split("\n"):
        l, r = line.split("-")
        rs = r.split(",")

        for e in rs:
            if e not in conns:
                conns[e] = []
        if l not in conns:
            conns[l] = []
        if l in conns:
            for e in rs:
                conns[l].append(e)
                conns[e].append(l)

    size = len(conns)
    size = int(math.sqrt(size))

    # find corners
    corners = []
    for e in conns:
        if len(conns[e]) == 2:
            corners.append(e)

    # 1 2 3
    coords = [(47, 30), (29, 59), (56, 35)]
    if size <= 3:
        coords = [(11, 20), (10, 22), (12, 20)]

    # unexplored neighbors
    queues = {}
    for i in range(4):
        queues[i + 1] = set()
    for p in conns:
        queues[len(conns[p])].add(p)


    while True:
        p = None 
        for i in range(1, 5):
            if len(queues[i]) > 0:
                p = queues[i].pop()
                break
        if p is None:
            break

        

    return

for file in filenames:
    with open(file) as f:
        txt = f.read()
        print(file, "p1: ", p1(txt))
        print(file, "p2: ", p2(txt))