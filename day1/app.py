def solve_easy(rotations: list[int]):
    num = 50
    sum = 0
    for rot in rotations:
        num += rot
        num %= 100
        if num == 0:
            sum += 1
    return sum

def solve_hard(rotations: list[int]):
    num = 50
    sum = 0
    for rot in rotations:
        # left rotation
        if rot < 0:
            # rotate goes *to* zero
            if num + rot == 0:
                sum += 1
                num = 0

            # rotate goes *through* zero
            elif num + rot < 0:
                if num == 0:
                    sum -= 1 # doesn't trigger
                num += rot
                sum += -num // 100 + 1

            else:
                num += rot


        
        # right rotation
        else:
            num += rot
            sum += num // 100
        
        num %= 100
    return sum