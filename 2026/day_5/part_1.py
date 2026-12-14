import re

def read_from_file(file_name: str) -> str:
    with open(file_name, "r") as file:
        line = file.read()

    return line


def press_append(screen, val):
    # val = [n]
    val = int(val[1])

    if screen == 0:
        return val

    return (screen * 10) + (val % 10)


def press_multiply(screen, val):
    # val = [*n]
    val = int(val[-2])

    if screen == 0:
        return 0

    return screen * val


def press_divide(screen, val):
    # val = [/n]
    val = int(val[-2])

    if screen == 0:
        return 0

    return screen // val


def press_replace(screen, val):

    # parse val
    fr, to = val[1], val[-2]

    if screen == 0:
        return int(to)

    return int(str(screen).replace(fr, to))


def press_oct(screen):
    return int(oct(screen)[2:])


def press_bksp(screen):
    return screen // 10


def get_sum() -> int:
    file_name = "input.txt"
    lines = read_from_file(file_name)

    instructions = lines.split()

    current = set()
    current.add(0)
    all_numbers = set()
    all_numbers.add(0)

    for i in range(3):
        nxt = set()
        # for each number in current
        for num in current:
            # for each available button
            for ins in instructions:
                # apply button

                if bool(re.fullmatch(r'\[\d\]', ins)):
                    res = press_append(num, ins)

                if bool(re.fullmatch(r'\[\*\d+\]', ins)):
                    res = press_multiply(num, ins)

                if bool(re.fullmatch(r'\[\/\d+\]', ins)):
                    res = press_divide(num, ins)

                if bool(re.fullmatch(r'\[\d->\d\]', ins)):
                    res = press_replace(num, ins)

                if bool(re.fullmatch(r'\[oct\]', ins)):
                    res = press_oct(num)

                if bool(re.fullmatch(r'\[bksp\]', ins)):
                    res = press_bksp(num)

                nxt.add(res)

        all_numbers = all_numbers.union(nxt)
        current = nxt

    total = sum(all_numbers)

    return total


def main() -> None:
    sum = get_sum()
    print(sum)


if __name__ == "__main__":
    main()
