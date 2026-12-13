filenames = [
    "sample.txt",
    "input.txt", 
]
import sys
sys.setrecursionlimit(10000)


def appe(v, b):
    if v == 0:
        return int(b)
    return int(str(v) + b) 

def mult(v, b):
    return v * int(b)
def div(v, b):
    return v // int(b)
def arr(v, f, t):
    res = ""
    for e in str(v):
        if e == f:
            res += t
        else:
            res += e
    return int(res)
def oct(v):
    return int(format(v, "o"))
def bksp(v):
    if v == 0:
        return 0
    if len(str(v)) == 1:
        return 0
    return int(str(v)[:-1])

def apply_button(v, b):
    if len(b) == 1:
        v = appe(v, b)
    elif b[0] == "*":
        v = mult(v, b[1])
    elif b[0] == "/":
        v = div(v, b[1])
    elif b[0] == "o":
        v = oct(v)
    elif b[0] == "b":
        v = bksp(v)
    else:
        f, t = b.split("->")
        v = arr(v, f, t)
    return v
def p1(inp): 
    buttons = [e[1:-1] for e in inp.split(" ")]
    values = set()
    for b1 in buttons:
        for b2 in buttons:
            for b3 in buttons:
                values.add(
                    apply_button(apply_button(apply_button(0, b1), b2), b3)
                )

    return sum(values)


def p2(inp):
    buttons = [e[1:-1] for e in inp.split(" ")]
    values = set()

    def dfs(v):
        if v in values:
            return
        values.add(v)
        for b in buttons:
            new_v = apply_button(v, b)
            if len(str(new_v)) > 4:
                continue
            dfs(new_v)

    dfs(0)
    return sum(values)
            



for file in filenames:
    with open(file) as f:
        txt = f.read()
        print(file, "p1: ", p1(txt))
        print(file, "p2: ", p2(txt))