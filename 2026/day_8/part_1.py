def read_from_file(file_name: str) -> str:
    with open(file_name, "r") as file:
        line = file.read()

    return line


def parse(lines):
    seed = list(lines[0].split()[-1])
    start = int(lines[1].split()[-1])
    length = int(lines[2].split()[-1])

    return seed, start, length


def get_sum():
    file_name = "input.txt"
    lines = read_from_file(file_name).split("\n")

    seed, start, length = parse(lines)

    # extend seed
    n = 0

    while len(seed) <= start:
        reverse = seed[n:(2*n)+1][::-1]
        seed.extend(reverse)

        n += 1

    total = "".join(seed[start-1:start-1+length])

    return total


def main() -> None:
    sum = get_sum()
    print(sum)


if __name__ == "__main__":
    main()
