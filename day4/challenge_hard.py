def try_get_pos(map: list[list[str]], x: int, y: int):
    if x < 0 or x >= len(map[0]):
        return 0
    
    if y < 0 or y >= len(map):
        return 0
    
    return int(map[y][x] == "@")

def total_adjacents(map: list[list[str]], x: int, y: int):
    total = 0
    for y_off in range(-1, 2):
        for x_off in range(-1, 2):
            total += try_get_pos(map, x + x_off, y + y_off)

    total -= 1 # remove current node!
    
    return total 

def remove_papers(map: list[list[str]]) -> tuple[list[list[str]], int]:
    total = 0
    for y in range(len(map)):
        for x in range(len(map[y])):
            if map[y][x] == "@":
                if (total_adjacents(map, x, y) < 4):
                    map[y][x] = "."
                    total += 1

    return map, total

def solve_hard(map: list[list[str]]):
    total = 0
    map, num = remove_papers(map)
    while num != 0:
        total += num
        map, num = remove_papers(map)

    return total
