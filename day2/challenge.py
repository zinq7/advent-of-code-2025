# redundant looping: range variation is at most one
def get_num_ids_in_large_range(range_min: str, range_max: str):
    # print(f"checking range {range_min}-{range_max}")
    total = 0
    width = 2
    while (width <= len(range_max)):
        if len(range_min) > width:
            width += 2
            continue
        
        zero_padded = range_min
        if len(range_min) < width:
            num_zeros = width - 1
            zero_padded = "1" + ("0" * num_zeros)

        nine_subbed = range_max
        if len(range_max) > width:
            nine_subbed = "9" * width

        # print(f"actually checking {zero_padded}-{nine_subbed}")
        total += get_num_ids_in_single_range(zero_padded, nine_subbed)
        width += 2
    
    return total
        

# caveat: assumes ranges are odd
def get_num_ids_in_single_range(range_min: str, range_max: str):
    # print(f"check {range_min} v {range_max}")
    mid = len(range_max) // 2

    min_left = int(range_min[0:mid])
    max_left = int(range_max[0:mid])

    min_right = int(range_min[mid:])
    max_right = int(range_max[mid:])
    
    # case 1: left sides are identical
    if min_left == max_left:
        # at most one "valid id"
        if min_right <= min_left and min_left <= max_right:
            # print(f"found one invalid id between {range_min} and {range_max}: {min_left}{min_left}")
            return int(f"{min_left}{min_left}")
        
        return 0
    
    # case 2: they are not identical
    if max_left > min_left:
        total = list(range(min_left + 1, max_left)) # max_left - min_left - 1 # all but edge case
        total = [int(f"{a}{a}") for a in total]

        # bottom edge [1312] vs 1314
        if min_right <= min_left:
            total.insert(0, int(f"{min_left}{min_left}"))

        # top edge max of [1412] vs 1415
        if max_right >= max_left:
            total.append(int(f"{max_left}{max_left}"))

        # print(f"invalid ids between {range_min} and {range_max}: {total}")
        return sum(total)
    
    return 0 


def solve_easy(range_sets: list[tuple[int, int]]):
    total = 0
    for set in range_sets:
        range_min = set[0]
        range_max = set[1]
        if len(range_max) % 2 == 1:
            if len(range_min) == len(range_max):
                continue # between two equally long even numbers

            nine_bar = "9" * (len(range_max) - 1) # cut off primary digit?

            total += get_num_ids_in_large_range(range_min, nine_bar) # 99 is as strong as basically not being there
        else:
            total += get_num_ids_in_large_range(range_min, range_max)


    return total

