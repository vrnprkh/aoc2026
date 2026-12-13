from collections import Counter

filenames = [
    "input.txt", 
    "sample.txt"
]

colors = {
    "r" : 0,
    "o" : 1,
    "y" : 2,
    "g" : 3,
    "b" : 4,
    "v" : 5
}
def p1(inp):
    distance = 0
    last = "r"
    for e in inp:
        p1 = colors[last]
        p2 = colors[e]
        if p2 <= p1:
            p2 += 6
        distance += p2 - p1
        last = e
    return distance

def p2(inp):
    counts = Counter(inp)
    order = ["r", "v", "b", "g", "y", "o"]
    return p1("".join([e * counts[e] for e in order])
)


for file in filenames:
    with open(file) as f:
        txt = f.read()
        print(file, "p1: ", p1(txt))
        print(file, "p2: ", p2(txt))