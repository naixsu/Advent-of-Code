
def read_from_file(file_name: str) -> str:
    with open(file_name, "r") as file:
        line = file.read()

    return line


def parse(lines):
    seed = list(lines[0].split()[-1])
    start = int(lines[1].split()[-1])
    length = int(lines[2].split()[-1])

    return seed, start, length


def find_step(position, seed_length):
    low = 1
    high = 1

    while seed_length + high * (high + 1) // 2 < position:
        high *= 2

    while low < high:
        mid = (low + high) // 2

        total = seed_length + mid * (mid + 1) // 2

        if total >= position:
            high = mid
        else:
            low = mid + 1

    return low


def get_char(seed, position):
    seed_length = len(seed)

    while position > seed_length:
        n = find_step(position, seed_length)

        previous_length = seed_length + (n - 1) * n // 2

        position = 2 * n - position + previous_length

    return seed[position - 1]


def get_sum():
    file_name = "input.txt"
    lines = read_from_file(file_name).split("\n")

    seed, start, length = parse(lines)

    # part 2 adjustment
    start += 100000000000000

    password = ""

    for position in range(start, start + length):
        password += get_char(seed, position)

    return password


def main() -> None:
    password = get_sum()
    print(password)


if __name__ == "__main__":
    main()
