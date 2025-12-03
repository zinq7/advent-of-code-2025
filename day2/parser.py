from day2.challenge import solve_easy
from day2.challenge_hard import solve_hard

def solve(lines: list[str]):
    sets = []
    all = lines[0]
    pairs = all.split(",")

    for p in pairs:
        sets.append(p.split("-"))

    print(solve_easy(sets))
    print(solve_hard(sets))

