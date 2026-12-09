def read_from_file(file_name: str) -> str:
    with open(file_name, "r") as file:
        line = file.read()

    return line


def is_valid(base, ins_len):
    colors = ["r", "o", "y", "g", "b", "v"]
    found = [None] * ins_len

    for i in range(len(base)):
        idx = i % ins_len

        if base[i] == "?":
            continue

        if base[i] in colors:
            if found[idx] is not None and found[idx] != base[i]: # already color in this idx
                return False

            found[idx] = base[i]
            continue

    return True


def get_least_instructions(line):
    base = [c for c in line]
    ins_len = 1

    for i in range(1, len(line) + 1):
        ins_len = i
        valid = is_valid(base, ins_len)

        if valid:
            break

    return ins_len


def get_sum() -> int:
    file_name = "input.txt"
    lines = read_from_file(file_name).split("\n")
    new_line = "".join([line for line in lines])

    total = get_least_instructions(new_line)

    return total


def main() -> None:
    sum = get_sum()
    print(sum)


if __name__ == "__main__":
    main()
