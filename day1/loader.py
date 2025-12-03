from app import solve_easy, solve_hard

FILE = "input.txt"
f = open(FILE, "r")

arr = []
for line in f.readlines():
    if line.startswith("R"):
        arr.append(int(line[1:]))
    else:
        arr.append(-int(line[1:]))
    
    # print(f"{line} -> {arr[len(arr) - 1]}")

print(solve_easy(arr))    

print(solve_hard(arr))    