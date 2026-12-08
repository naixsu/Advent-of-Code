def read_from_file(file_name: str) -> str:
    with open(file_name, "r") as file:
        line = file.read()

    return line


def in_bounds(grid_size, coords) -> bool:
    row, col = coords
    rows, cols = grid_size

    return 0 <= row < rows and 0 <= col < cols


def get_vector(a, b):
    return (b[0] - a[0], b[1] - a[1])


def add_vector(point, vector):
    return (
        point[0] + vector[0],
        point[1] + vector[1]
    )


def get_pairs(lines, row, col):
    pairs = []

    for r, line in enumerate(lines):
        for c, char in enumerate(line):
            if char == "#" and (r, c) != (row, col):
                pairs.append((r, c))

    return pairs


def is_square(grid_size, lines, key, val):
    squares = []

    a = key
    b = val
    v = get_vector(a, b)

    # Clockwise
    cl = (v[1], -v[0])
    c = add_vector(b, cl)
    d = add_vector(a, cl)

    if (
        in_bounds(grid_size, a) and
        in_bounds(grid_size, b) and
        in_bounds(grid_size, c) and
        in_bounds(grid_size, d)
    ) and (
        lines[a[0]][a[1]] == "#" and
        lines[b[0]][b[1]] == "#" and
        lines[c[0]][c[1]] == "#" and
        lines[d[0]][d[1]] == "#"
    ):
        squares.append((a, b, c, d))

    # Counterclockwise
    cc = (-v[1], v[0])
    c = add_vector(b, cc)
    d = add_vector(a, cc)

    if (
        in_bounds(grid_size, a) and
        in_bounds(grid_size, b) and
        in_bounds(grid_size, c) and
        in_bounds(grid_size, d)
    ) and (
        lines[a[0]][a[1]] == "#" and
        lines[b[0]][b[1]] == "#" and
        lines[c[0]][c[1]] == "#" and
        lines[d[0]][d[1]] == "#"
    ):
        squares.append((a, b, c, d))

    return squares




def get_sum() -> int:
    file_name = "input.txt"
    lines = read_from_file(file_name).split("\n")
    lines = [list(line) for line in lines]
    grid_size = len(lines), len(lines[0])

    total = 0
    pairs = {}
    found_squares = set()

    for row, line in enumerate(lines):
        for col, char in enumerate(line):
            if char == "#":
                pairs[(row, col)] = get_pairs(lines, row, col)

    for key, val in pairs.items():
        for v in val:
            squares = is_square(grid_size, lines, key, v)

            for square in squares:
                square_key = tuple(sorted(square))

                if square_key not in found_squares:
                    found_squares.add(square_key)
                    total += 1

    return total

def main() -> None:
    sum = get_sum()
    print(sum)


if __name__ == "__main__":
    main()
