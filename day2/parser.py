import sys
from challenge import solve_easy
from challenge_hard import solve_hard

def run(file: str):
    sets = []

    f = open(file, "r")
    all = f.readline()
    pairs = all.split(",")

    for p in pairs:
        sets.append(p.split("-"))

    print(solve_easy(sets))
    print(solve_hard(sets))

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "solve":
        run("input.txt")
    else:
        run("sample.txt")