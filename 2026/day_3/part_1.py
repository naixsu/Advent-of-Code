def read_from_file(file_name: str) -> str:
    with open(file_name, "r") as file:
        line = file.read()

    return line


def in_bounds(grid_size, coords) -> bool:
    row, col = coords
    rows, cols = grid_size

    return 0 <= row < rows and 0 <= col < cols


def find_counter_parts(lines, row, col):
    counts = []

    for c in range(col + 1, len(lines[row])):
        if lines[row][c] == "#":
            counts.append(c - col)

    return counts


def find_counter_part(lines, row, col):
    count = 0

    for c in range(col, len(lines[row])):
        if lines[row][c] == "#" and (row, c) != (row, col):
            break

        count += 1

    return count


def is_square(grid_size, lines, row, col):
    counts = find_counter_parts(lines, row, col)
    valid_squares = []

    for count in counts:
        if not (
            in_bounds(grid_size, (row, col+count)) and
            in_bounds(grid_size, (row+count, col+count)) and
            in_bounds(grid_size, (row+count, col))
        ):
            continue

        top_right = lines[row][col+count]
        bottom_right = lines[row+count][col+count]
        bottom_left = lines[row+count][col]

        if top_right == bottom_right == bottom_left:
            valid_squares.append([
                (row, col),
                (row, col + count),
                (row + count, col + count),
                (row + count, col)
            ])

    return bool(valid_squares), valid_squares


def get_sum() -> int:
    file_name = "input.txt"
    lines = read_from_file(file_name).split("\n")
    lines = [list(line) for line in lines]
    grid_size = len(lines), len(lines[0])
    total = 0

    for row, line in enumerate(lines):
        for col, char in enumerate(line):
            if char == "#":
                isq, vals = is_square(grid_size, lines, row, col)

                if isq:
                    total += len(vals)

    return total


def main() -> None:
    sum = get_sum()
    print(sum)


if __name__ == "__main__":
    main()
