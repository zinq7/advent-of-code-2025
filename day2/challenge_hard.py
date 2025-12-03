found = {}

# shitty duplicate checking, ideally code does it better and this seems way too pythonic
def reset():
    global found
    found = {}

# assumes subset is the start of both range min and range max: see if the string is within 
def solve_if_valid(subset: int, range_min: str, range_max: str):
    bottom_clamped = True
    top_clamped = True

    step = len(str(subset))
    max_len = len(range_min)
    index = 0
    while index < max_len:
        min_sub = int(range_min[index : index + step])
        max_sub = int(range_max[index : index + step])

        if bottom_clamped and min_sub > subset:
            return False
        
        if top_clamped and max_sub < subset:
            return False
        
        if min_sub < subset:
            top_clamped = False

        if max_sub > subset:
            bottom_clamped = False

        index += step

    return int(str(subset) * (max_len // step))

# solves the range with a given subset width, returns 0 if non-divisible
def solve_with_width(range_min: str, range_max: str, width):
    if len(range_min) % width != 0:
        return 0 # indivisble
    
    total = []
    divisions = len(range_min) // width
    
    # first partition group
    min_sub_left = int(range_min[0:width]) 
    max_sub_left = int(range_max[0:width])

    # case one: no leeway
    if min_sub_left == max_sub_left:
        temp_solved = solve_if_valid(min_sub_left, range_min, range_max)
        if temp_solved in found:
            return 0
        
        if temp_solved:
            found[temp_solved] = 1
            print(f"found singular invalid: {temp_solved} from range {range_min} to {range_max}")
            total.append(temp_solved)
    
    # case two: potential leeway
    else:         
        # potential first?
        # warning: redundant as fuck code, exists in three spots
        i = 0
        flag = True
        clamp = True
        while i < divisions:
            sub = int(range_min[i * width: i * width + width])
            if clamp and sub > min_sub_left:
                flag = False
                break
            elif sub < min_sub_left:
                clamp = False
            i += 1

        if flag:
            res = int(str(min_sub_left) * divisions)
            if not res in found:
                found[res] = 1
                total.append(res)

        # all freebies in the middle
        freebies = list(range(min_sub_left + 1, max_sub_left))
        for free in freebies:
            res = int(str(free) * divisions)
            if not res in found:
                print(f"freebie: {res}")
                found[res] = 1
                total.append(res) # cursed string in casting

        # potential last?
        i = 0
        flag = True
        clamp = True
        while i < divisions:
            sub = int(range_max[i * width: i * width + width])
            if clamp and sub < max_sub_left:
                flag = False
                break
            if sub > max_sub_left:
                clamp = False
            i += 1

        if flag:
            res = int(str(max_sub_left) * divisions)
            if not res in found:
                found[res] = 1
                total.append(res)

        if len(total) > 0:
            print(f"found invalids: {total} from {range_min} to {range_max}")

    return sum(total)



def solve_ids_hard(range_min: str, range_max: str):
    # print(f"solving {range_min} to {range_max}")
    total = 0
    max_width = len(range_max) // 2 # same size
    width = 1
    while width <= max_width:
        total += solve_with_width(range_min, range_max, width)
        width += 1

    return total


def solve_hard(id_sets: list[tuple[int, int]]):
    total = 0
    for set in id_sets:
        reset()
        range_min = set[0]
        range_max = set[1]

        # case 1: both numbers the same width
        if len(range_min) == len(range_max):
            total += solve_ids_hard(range_min, range_max)
        else:
            # consider 123-5124: do it in two steps
            # solve 1000-5124 and add
            zero_subbed = "1" + ("0" * len(range_min))
            total += solve_ids_hard(zero_subbed, range_max)

            # solve 123-999 and add
            nine_padded = "9" * len(range_min)
            total += solve_ids_hard(range_min, nine_padded)

    return total