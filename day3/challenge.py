def solve_single(bank: list[int]):
    maximum = -1
    max_index = -1
    index = 0
    for i in bank[:-1]:
        if i > maximum:
            maximum = i
            max_index = index
        index += 1

    total = 10 * maximum

    maximum = -1
    index = 0
    for i in bank[max_index + 1:]:
        if i > maximum:
            maximum = i

    total += maximum

    # print(f"max is {total}")
    return total

def solve_easy(batteries: list[list[int]]):
    total = 0
    for battery in batteries:
        total += solve_single(battery)

    return total