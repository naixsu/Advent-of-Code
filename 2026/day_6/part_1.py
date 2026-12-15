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


def get_sum() -> int:
    file_name = "input.txt"
    lines = read_from_file(file_name).split("\n")

    adjacency_list = get_adjacency_list(lines)
    degrees = get_degrees(adjacency_list)
    corners = get_corners(degrees)

    start = corners[0]
    visited = set()
    current = start

    while current:
        candidates = adjacency_list[current]
        visited.add(current)
        next_node = None

        for can in candidates:
            if degrees[can] < 4 and can not in visited:
                next_node = can
                break

        if next_node is None:
            break

        current = next_node

    total = 0

    while True:
        next_layer = set()

        for node in visited:
            for neighbor in adjacency_list[node]:
                if neighbor not in visited:
                    next_layer.add(neighbor)

        if len(next_layer) == 1:
            total = next_layer.pop()
            break

        visited = visited.union(next_layer)


    return total


def main() -> None:
    sum = get_sum()
    print(sum)


if __name__ == "__main__":
    main()
