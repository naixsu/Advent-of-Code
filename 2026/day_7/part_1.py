from collections import deque

def read_from_file(file_name: str) -> str:
    with open(file_name, "r") as file:
        line = file.read()

    return line


def parse_instructions(lines):
    instructions = {}

    for line in lines:
        split = line.split()
        key = split[0]

        # is at
        if split[2] == "at":
            coord = split[3].split(",")
            instructions[key] = (
                int(coord[0]),
                int(coord[1])
            )
        # is coord from
        elif split[3] == "from":
            coord = split[2].split(",")
            instructions[key] = (
                (int(coord[0]), int(coord[1])),
                split[4]
            )
        # is between
        elif split[2] == "between":
            instructions[key] = (
                split[3],
                split[5]
            )

    return instructions


def get_midpoint(a, b):
    return (
        (a[0] + b[0]) // 2,
        (a[1] + b[1]) // 2
    )


def get_relative(base, offset):
    return (
        base[0] + offset[0],
        base[1] + offset[1]
    )


def get_loc(instructions, start):
    known = {}

    for key, val in instructions.items():
        if type(val[0]) == int and type(val[1]) == int:
            known[key] = val

    queue = deque([start])

    while queue:
        current = queue[-1]

        if current in known:
            queue.pop()
            continue

        val = instructions[current]
        first, second = val[0], val[1]

        if first in known and second in known:
            first_val = known[first]
            second_val = known[second]

            res = get_midpoint(first_val, second_val)

            known[current] = res

        elif first in known and second not in known:
            queue.append(second)

        elif first not in known and second in known:
            if first in instructions:
                queue.append(first)
                continue

            second_val = known[second]
            first_val = get_relative(second_val, first)
            known[current] = first_val

        else:
            queue.append(second)

    return known


def get_sum() -> int:
    file_name = "input.txt"
    lines = read_from_file(file_name).split("\n")

    start = "SHOVEL"
    instructions = parse_instructions(lines)

    start_loc = get_loc(instructions, start)

    total = start_loc[start]

    return total


def main() -> None:
    sum = get_sum()
    print(sum)


if __name__ == "__main__":
    main()
