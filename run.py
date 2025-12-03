import sys

WORKING_DAY = "2"

def read(file: str, day: int):
    f = open(f"day{day}/{file}", "r")
    return f.readlines()

if __name__ == "__main__":
    if len(sys.argv) > 1:
        daynum = sys.argv[1]
        if "test" in sys.argv:
            lines = read("test.txt", daynum)
        elif "solve" in sys.argv:
            lines = read("input.txt", daynum)
        else: 
            lines = read("sample.txt", daynum)

        exec(f"from day{daynum}.parser import solve\nsolve(lines)")
    else:
        lines = read("sample.txt", WORKING_DAY)
        exec(f"from day{WORKING_DAY}.parser import solve\nsolve(lines)")