from day4.challenge import solve_easy
from day4.challenge_hard import solve_hard

def solve(lines: list[str]):
    map: list[list[str]] = []
    for l in lines:
        row = list(l[:-1])
        map.append(row)
    
    print(solve_easy(map))
    print(solve_hard(map))
