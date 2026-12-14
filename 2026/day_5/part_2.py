import re
from collections import deque


def read_from_file(file_name: str) -> str:
    with open(file_name, "r") as file:
        line = file.read()

    return line


def press_append(screen, val):
    # val = [n]
    val = int(val[1])

    if screen == 0:
        return val

    # check if result can go beyond 4 digits
    res = (screen * 10) + (val % 10)

    if len(str(res)) > 4:
        return screen

    return res


def press_multiply(screen, val):
    # val = [*n]
    val = int(val[-2])

    if screen == 0:
        return 0

    # check if result can go beyond 4 digits
    res = screen * val

    if len(str(res)) > 4:
        return screen

    return res


def press_divide(screen, val):
    # val = [/n]
    val = int(val[-2])

    if screen == 0:
        return 0

    # check if result can go beyond 4 digits
    # might not happen but gonna make sure
    res = screen // val

    if len(str(res)) > 4:
        return screen    

    return res


def press_replace(screen, val):

    # parse val
    fr, to = val[1], val[-2]

    if screen == 0:
        return int(to)

    # check if result can go beyond 4 digits
    # might not happen but gonna make sure
    res = int(str(screen).replace(fr, to))

    if len(str(res)) > 4:
        return screen    

    return res


def press_oct(screen):
    # check if result can go beyond 4 digits
    # might not happen but gonna make sure
    res = int(oct(screen)[2:])

    if len(str(res)) > 4:
        return screen    

    return res


def press_bksp(screen):
    # check if result can go beyond 4 digits
    # might not happen but gonna make sure
    res = screen // 10

    if len(str(res)) > 4:
        return screen    

    return res


def get_sum() -> int:
    file_name = "input.txt"
    lines = read_from_file(file_name)

    instructions = lines.split()

    visited = set()
    queue = deque([0])

    while queue:
        curr = queue.popleft()

        if curr in visited:
            continue

        visited.add(curr)

        for ins in instructions:
            if bool(re.fullmatch(r'\[\d\]', ins)):
                res = press_append(curr, ins)

            if bool(re.fullmatch(r'\[\*\d+\]', ins)):
                res = press_multiply(curr, ins)

            if bool(re.fullmatch(r'\[\/\d+\]', ins)):
                res = press_divide(curr, ins)

            if bool(re.fullmatch(r'\[\d->\d\]', ins)):
                res = press_replace(curr, ins)

            if bool(re.fullmatch(r'\[oct\]', ins)):
                res = press_oct(curr)

            if bool(re.fullmatch(r'\[bksp\]', ins)):
                res = press_bksp(curr)

            queue.append(res)

    total = sum(visited)

    return total


def main() -> None:
    sum = get_sum()
    print(sum)


if __name__ == "__main__":
    main()
