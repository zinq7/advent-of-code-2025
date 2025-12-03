def solve_easy(rotations: list[int]):
    num = 50
    sum = 0
    for rot in rotations:
        num += rot
        num %= 100
        if num == 0:
            sum += 1
    return sum

