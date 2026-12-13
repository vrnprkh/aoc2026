filenames = [
    "sample.txt",
    "input.txt", 
]

def p1(inp):
    r = inp.split("\n")
    count = 0
    for y1 in range(len(r)):
        for x1 in range(len(r[0])):
            if r[y1][x1] == ".":
                continue
            for y2 in range(len(r)):
                for x2 in range(len(r[0])):
                    if y1 < y2 and x1 < x2 and y2 - y1 == x2 - x1:
                        if r[y1][x1] == "#" and r[y1][x2] == "#" and r[y2][x1] == "#" and r[y2][x2] == "#":
                            count += 1
    return count


# clockwise
def gen_square(x, y, dx, dy):
    return [(x, y), (x + dx, y + dy), (x + dx - dy, y + dy + dx), (x - dy, y + dx)]

def p2(inp):
    r = inp.split("\n")
 
    count = 0
    for y in range(len(r)):
        for x in range(len(r[0])):
            if r[y][x] != "#":
                continue
            for dx in range(1, len(r[0])):
                for dy in range(0, len(r)):
                    points = gen_square(x, y, dx, dy)
                    skip = False
                    for p in points:
                        if p[0] < 0 or p[1] < 0 or p[0] >= len(r[0]) or p[1] >= len(r):
                            skip = True
                            break
                        elif r[p[1]][p[0]] == ".":
                            skip = True
                            break
                    if skip:
                        continue
                    count += 1
    return count

for file in filenames:
    with open(file) as f:
        txt = f.read()
        print(file, "p1: ", p1(txt))
        print(file, "p2: ", p2(txt))