from day1.challenge import solve_easy
from day1.challenge_hard import solve_hard

def solve(lines: list[str]):
    arr = []
    for line in lines:
        if line.startswith("R"):
            arr.append(int(line[1:]))
        else:
            arr.append(-int(line[1:]))

    print(solve_easy(arr))    
    print(solve_hard(arr))    