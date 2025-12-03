def solve_single(bank: list[int], num_batteries: int):
    if num_batteries == 0:
        return 0
    
    if num_batteries == 1:
        return find_max(bank)[0]
    
    maximum, max_index = find_max(bank[:-(num_batteries - 1)])
    num_batteries -= 1

    return maximum * (10 ** num_batteries) + solve_single(bank[max_index + 1:], num_batteries)

def find_max(array: list[int]) -> tuple[int, int]:
    maximum = -1
    max_index = -1
    index = 0
    for i in array:
        if i > maximum:
            maximum = i
            max_index = index
        index += 1

    return (maximum, max_index)

def solve_hard(batteries: list[list[int]]):
    total = 0
    for battery in batteries:
        num = solve_single(battery, 12)
        print(num)
        total += num

    return total