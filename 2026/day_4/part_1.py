def read_from_file(file_name: str) -> str:
    with open(file_name, "r") as file:
        line = file.read()

    return line


def is_valid(pos, ins_len):
    valid = True

    colors = ["r", "o", "y", "g", "b", "v"]

    for i in range(ins_len):
        count = 0
        for val in pos[i]:
            if val == "?":
                continue
            if val in colors:
                count += 1
        if count > 1:
            valid = False
            break

    return valid


def get_all_from_index(base, index, ins_len):
    val = set()

    for i in range(len(base)):
        if i % ins_len == index:
            val.add(base[i])

    return val


def get_least_instructions(line):
    base = [c for c in line]
    ins_len = 1

    for i in range(1, len(line) + 1):
        ins_len = i

        pos = {}
        for i in range(ins_len):
            pos[i] = get_all_from_index(base, i, ins_len)

        valid = is_valid(pos, ins_len)

        if valid:
            break

    return ins_len


def get_sum() -> int:
    file_name = "input.txt"
    lines = read_from_file(file_name).split("\n")

    total = 0

    for line in lines:
        total += get_least_instructions(line)

    return total


def main() -> None:
    sum = get_sum()
    print(sum)


if __name__ == "__main__":
    main()
