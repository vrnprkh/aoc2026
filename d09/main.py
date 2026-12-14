import sys
sys.setrecursionlimit(20000)
filenames = [
    "sample.txt",
    "input.txt", 
]

directions = {
    "|" : ((0, 1), (0, -1)),
    "-" : ((1, 0), (-1, 0)),
    "F" : ((1, 0), (0, 1)),
    "7" : ((-1, 0), (0, 1)),
    "L" : ((1, 0), (0, -1)),
    "J" : ((-1, 0), (0, -1)),
}
# paired to opposite
OFFSETS = {
    ( 0, 1) : ( 0, -1), 
    ( 0,-1) : ( 0, 1), 
    ( 1, 0) : (-1, 0), 
    (-1, 0) : ( 1, 0),
}
inverse = {}
COSTS = {
    "|" : 2,
    "-" : 3,
    "F" : 5,
    "7" : 7,
    "L" : 11,
    "J" : 13
}
for d in directions:
    directions[d] = tuple(sorted(directions[d]))
    inverse[directions[d]] = d

def time_board(board):
    res = 0
    for y, row in enumerate(board):
        for x, e in enumerate(row):
            if e not in COSTS:
                continue
            res += COSTS[e] * (1 + y + x * 1000)

    return res 

def partial_repair(board):
    def dfs(x, y):
        if board[y][x] != ".":
            return
        # determine offset options for current x, y
        options = []
        required_options = []
        for offset in OFFSETS:
            dx, dy = offset
            nx, ny = x + dx, y + dy

            if nx < 0 or ny < 0 or nx >= len(board[0]) or ny >= len(board):
                continue

            trace = board[ny][nx]
            if trace == "#":
                continue
            if trace == ".":
                options.append(offset)
                continue

            dirs = directions[trace]

            comp = OFFSETS[offset]
            if comp in dirs:
                options.append(offset)
                required_options.append(offset)
        if len(required_options) == 2:
            options = required_options
        if len(options) == 2:
            options = tuple(sorted(options))
            board[y][x] = inverse[options]
            for o in options:
                dx, dy = o
                nx, ny = dx + x, dy + y 
                dfs(nx, ny)

    last_score = 0
    while True: 
        for y, row in enumerate(board):
            for x, e in enumerate(row):
                dfs(x, y)
        score = time_board(board)
        if last_score == score:
            return
        last_score = score 


def validate_loop(board, start):
    visited = set()
    cx, cy = start

    while (cx, cy) not in visited:
        visited.add((cx, cy))
        if board[cy][cx] == ".":
            return None 
        o1, o2 = directions[board[cy][cx]]

        dx, dy = o1

        if (cx + dx, cy + dy) in visited:
            dx, dy = o2
        cx += dx
        cy += dy
    return len(visited)




# assume board is already partially repared
def full_repair(board):
    target = 0
    for y, row in enumerate(board):
        for x, e in enumerate(row):
            if e != "#":
                target += 1
                start = (x, y)
    

    def dfs(x, y, depth = 0):
        if y >= len(board):
            return validate_loop(board, start) == target

        if board[y][x] != ".":
            return dfs((x + 1) % len(board[0]), y + (x + 1) // len(board), depth + 1)

        options = []
        required_options = []
        for offset in OFFSETS:
            dx, dy = offset
            nx, ny = x + dx, y + dy
            if nx < 0 or ny < 0 or nx >= len(board[0]) or ny >= len(board):
                continue
            trace = board[ny][nx]
            if trace == "#":
                continue
            if trace == ".":
                options.append(offset)
                continue
            dirs = directions[trace]

            comp = OFFSETS[offset]
            if comp in dirs:
                options.append(offset)
                required_options.append(offset)

        if len(options) < 2:
            return False
        if len(required_options) > 2:
            return False
        if len(required_options) == 1:
            for e in options:
                if e != required_options[0]:
                    key = tuple(sorted([e, required_options[0]]))
                    board[y][x] = inverse[key]

                    l_check = validate_loop(board, (x, y))
                    if l_check is not None and l_check < target:
                        continue 

                    if dfs((x + 1) % len(board[0]), y + (x + 1) // len(board), depth + 1):
                        return True

            board[y][x] = "."
            return False
        if len(required_options) == 2:
            options = required_options
        for p1 in range(len(options)):
            for p2 in range(p1 + 1, len(options)):
                key = tuple(sorted([options[p1], options[p2]]))
                if key not in inverse:
                    print(options, p1, p2)
                    assert False
                board[y][x] = inverse[key]
                l_check = validate_loop(board, (x, y))
                if l_check is not None and l_check < target:
                    continue
                if dfs((x + 1) % len(board[0]), y + (x + 1) // len(board), depth + 1):
                    return True

        board[y][x] = "."
        return False
    dfs(0,0)

def p1(inp):
    board = [list(e) for e in inp.split("\n")]
    partial_repair(board)
    # [print("".join(e)) for e in board]
    return time_board(board)

def p2(inp):
    board = [list(e) for e in inp.split("\n")]
    partial_repair(board)
    full_repair(board)
    # [print("".join(e)) for e in board]

    

    return time_board(board)  
    


for file in filenames:
    with open(file) as f:
        txt = f.read()
        print(file, "p1: ", p1(txt))
        print(file, "p2: ", p2(txt))