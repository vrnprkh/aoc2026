filenames = [
    "input.txt", 
    "sample.txt"
]



def p1(inp):
    return



def p2(inp): 
    return


for file in filenames:
    with open(file) as f:
        txt = f.read()
        print(file, "p1: ", p1(txt))
        print(file, "p2: ", p2(txt))