import math
filenames = [
    "input.txt", 
    "sample.txt"
]

def parse(inp):
    d = [e.split(": ")[-1] for e in inp.split("\n")]
    return d[0], int(d[1]), int(d[2])


def p1(inp):
    seed, start, length = parse(inp)
    n = 1
    p = 0
    while len(seed) < start + length:
        seed = seed + seed[p:p + n][::-1]
        p += 1
        n += 1
    return seed[start - 1: start - 1 + length]


# 0 indexed i
def find_base(i, seed_length):
    if i < seed_length:
        return i
    # find largest n < i
    n = math.floor((-1 + math.sqrt(1 - 4 * (2 * seed_length - 2 * i ))) // 2) + 1
    # group size of n
    group_start_index = int(n * (n - 1) / 2) + seed_length

    return find_base((n - 1) + n - i + group_start_index - 1, seed_length)


    

def p2(inp): 
    seed, start, length = parse(inp)
    res = ""
    start = 100000000000000 + start
    for i in range(start - 1, start + length - 1):
        res += seed[find_base(i, len(seed))]
    return res

for file in filenames:
    with open(file) as f:
        txt = f.read()
        print(file, "p1: ", p1(txt))
        print(file, "p2: ", p2(txt))