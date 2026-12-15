from collections import deque

def read_from_file(file_name: str) -> str:
    with open(file_name, "r") as file:
        line = file.read()

    return line


def get_adjacency_list(lines):
    ids = {}

    for line in lines:
        li = line.split("-")
        key = int(li[0])
        vals = [int(val) for val in li[1].split(",")]

        ids[key] = vals

    for key, val in list(ids.items()):
        for v in val:
            if v in ids:
                if key not in ids[v]:
                    ids[v].append(key)
            else:
                ids[v] = [key]

    return ids


def get_degrees(adjacency_list):
    degrees = {}

    for key, val in adjacency_list.items():
        degrees[key] = len(val)

    return degrees


def get_corners(degrees):
    corners = []

    for key, val in degrees.items():
        if val == 2:
            corners.append(key)

    return corners


def get_distances(start, adjacency_list):
    distances = {start: 0}
    queue = deque([start])

    while queue:
        current = queue.popleft()

        for neighbor in adjacency_list[current]:
            if neighbor not in distances:
                distances[neighbor] = distances[current] + 1
                queue.append(neighbor)

    return distances


def get_coordinates(adjacency_list):
    known = {
        # 1: (11, 20),
        # 2: (10, 22),
        # 3: (12, 20),
        1: (47, 30),
        2: (29, 59),
        3: (56, 35),
    }

    degrees = get_degrees(adjacency_list)
    corners = get_corners(degrees)

    a = corners[0]

    dist_a = get_distances(a, adjacency_list)

    # find the diagonally opposite corner
    opposite = max(
        (corner for corner in corners if corner != a),
        key=lambda corner: dist_a[corner]
    )

    # the remaining two corners are adjacent to A
    adjacent = [
        corner for corner in corners
        if corner != a and corner != opposite
    ]

    b, d = adjacent

    dist_b = get_distances(b, adjacency_list)
    dist_d = get_distances(d, adjacency_list)

    width = dist_a[b] + 1
    height = dist_a[d] + 1

    # calculate local coordinates
    local = {}

    for node in adjacency_list:
        da = dist_a[node]
        db = dist_b[node]
        dd = dist_d[node]

        col = (da - db + width - 1) // 2
        row = (da - dd + height - 1) // 2

        local[node] = (row, col)

    # find the correct rotation/reflection and translation
    transformations = [
        lambda r, c: (r, c),
        lambda r, c: (r, -c),
        lambda r, c: (-r, c),
        lambda r, c: (-r, -c),
        lambda r, c: (c, r),
        lambda r, c: (c, -r),
        lambda r, c: (-c, r),
        lambda r, c: (-c, -r),
    ]

    for transform in transformations:
        r1, c1 = transform(*local[1])

        # translation needed to place node 1 correctly
        offset_r = known[1][0] - r1
        offset_c = known[1][1] - c1

        valid = True

        for node, (expected_r, expected_c) in known.items():
            r, c = transform(*local[node])

            if (r + offset_r, c + offset_c) != (expected_r, expected_c):
                valid = False
                break

        if valid:
            return {
                node: (
                    transform(r, c)[0] + offset_r,
                    transform(r, c)[1] + offset_c
                )
                for node, (r, c) in local.items()
            }

    return local


def get_sum() -> int:
    file_name = "input.txt"
    lines = read_from_file(file_name).split("\n")

    adjacency_list = get_adjacency_list(lines)

    coords = get_coordinates(adjacency_list)

    total = coords[2026]

    return total


def main() -> None:
    sum = get_sum()
    print(sum)


if __name__ == "__main__":
    main()
