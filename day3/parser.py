from day3.challenge import solve_easy
from day3.challenge_hard import solve_hard

def solve(lines: list[str]):
    batteries: list[list[int]] = []
    for l in lines:
        battery_string = list(l[:-1])
        battery: list[int] = []
        for f in battery_string:
            battery.append(int(f))
        batteries.append(battery)
    
    print(solve_easy(batteries))
    print(solve_hard(batteries))
