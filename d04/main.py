import math
filenames = [
    "sample.txt",
    "input.txt", 
]

colors = "roygbv"



def min_l(barcode):
    for i, b in enumerate(barcode):
        if b == "?":
            return min(min_l(barcode[:i] + c + barcode[i+1:]) for c in colors)

    for l in range(1, len(barcode) + 1):
        sub = barcode[:l]
        full = sub * math.ceil(len(barcode) / l)
        if barcode in full:
            return l


def p1(inp):
    barcodes = inp.split("\n")
    res = 0
    count = 0
    for barcode in barcodes:
        res += min_l(barcode)
        count += 1
        print(count)
    
    return res


def p2(inp):
    barcode = "".join(inp.split("\n"))


    for l in range(1, len(barcode) + 1):
        valid = True 
        for offset in range(l):
            found = None
            for i in range(offset, len(barcode), l):
                if barcode[i] == "?":
                    continue
                if found is None:
                    found = barcode[i]
                    continue
                if barcode[i] != found:
                    valid = False
                    break
            if not valid:
                break
        if valid:
            return l
            





for file in filenames:
    with open(file) as f:
        txt = f.read()
        # print(file, "p1: ", p1(txt))
        print(file, "p2: ", p2(txt))