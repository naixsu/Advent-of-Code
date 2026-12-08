def read_from_file(file_name: str) -> str:
    with open(file_name, "r") as file:
        line = file.read()

    return line


def get_instructions(lines):
    instructions = []

    for line in lines[0]:
        instructions.append(line)

    return instructions


def sum_instructions(table, instructions):
    # Path is always
    # r -> o -> y -> g -> b -> v
    init_pos = "r"

    # o -> r = 5 (6-1)

    # y -> o = 5 (6-)
    # y -> r = 4

    # g -> y = 5
    # g -> o = 4
    # g -> r = 3

    # b -> g = 5 | 6 - abs(4 - 5)
    # b -> y = 4
    # b -> o = 3
    # b -> r = 2

    # v -> b = 5
    # v -> g = 4
    # v -> y = 3
    # v -> o = 2
    # v -> r = 1

    total = 0

    curr_pos = init_pos

    for ins in instructions:
        curr_val = table[curr_pos]
        next_val = table[ins]

        if next_val > curr_val:
            total += next_val - curr_val
        elif next_val == curr_val:
            total += 6
        else:
            total += 6 - abs(curr_val - next_val)
        curr_pos = ins

    return total


def get_sum() -> int:
    file_name = "input.txt"
    lines = read_from_file(file_name).split("\n")

    instructions = get_instructions(lines)
    table = {
        "r": 1, "o": 2, "y": 3,
        "g": 4, "b": 5, "v": 6,
    }


    freq = {}

    for ins in instructions:
        if ins in freq:
            freq[ins] += 1
        else:
            freq[ins] = 1

    # Reverse, higher index = most prio from "r"
    prio = ["o", "y", "g", "b", "v", "r"]
    instructions = []

    while prio:
        ins = prio.pop()

        if ins in freq:
            for i in range(freq[ins]):
                instructions.append(ins)

    total = sum_instructions(table, instructions)

    return total


def main() -> None:
    sum = get_sum()
    print(sum)


if __name__ == "__main__":
    main()
