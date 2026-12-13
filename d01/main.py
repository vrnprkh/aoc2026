filenames = [
    "input.txt", 
    "sample.txt"
]



def p1(inp):
    nums = [int(e) for e in inp.split()]

    o = {}

    for e in nums:
        if e in o:
            o[e] += 1
        else:
            o[e] = 1


    tups = [(k, v) for (k, v) in o.items()]

    best =  sorted(tups, key=lambda e: e[1])[-3:]
    res = [e[0] for e in best]

    r = 1
    for e in res:
        r *= e
    return r



def p2(inp):
    nums = [int(e) for e in inp.split()]

    o = {}

    for e in nums:
        if e in o:
            o[e] += 1
        else:
            o[e] = 1


    tups = [(k, v) for (k, v) in o.items()]

    best =  sorted(tups, key=lambda e: e[1])[:3]
    res = [e[0] for e in best]

    r = 1
    for e in res:
        r *= e
    return r


for file in filenames:
    with open(file) as f:
        txt = f.read()
        print(file, "p1: ", p1(txt))
        print(file, "p2: ", p2(txt))