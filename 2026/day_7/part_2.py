from fractions import Fraction


def read_from_file(file_name: str) -> str:
    with open(file_name, "r") as file:
        return file.read()


def parse_instructions(lines):
    instructions = []

    for line in lines:
        if not line.strip():
            continue

        split = line.split()
        key = split[0]

        if split[2] == "at":
            coord = split[3].split(",")
            instructions.append((
                "absolute",
                key,
                (int(coord[0]), int(coord[1]))
            ))

        elif split[3] == "from":
            coord = split[2].split(",")
            instructions.append((
                "relative",
                key,
                split[4],
                (int(coord[0]), int(coord[1]))
            ))

        elif split[2] == "between":
            instructions.append((
                "midpoint",
                key,
                split[3],
                split[5]
            ))

    return instructions


def get_equations(instructions):
    x_equations = []
    y_equations = []

    for ins in instructions:
        if ins[0] == "absolute":
            x_equations.append({
                ins[1]: 1,
                "result": ins[2][0]
            })
            y_equations.append({
                ins[1]: 1,
                "result": ins[2][1]
            })

        elif ins[0] == "relative":
            x_equations.append({
                ins[1]: 1,
                ins[2]: -1,
                "result": ins[3][0]
            })
            y_equations.append({
                ins[1]: 1,
                ins[2]: -1,
                "result": ins[3][1]
            })

        elif ins[0] == "midpoint":
            x_equations.append({
                ins[1]: 2,
                ins[2]: -1,
                ins[3]: -1,
                "result": 0
            })
            y_equations.append({
                ins[1]: 2,
                ins[2]: -1,
                ins[3]: -1,
                "result": 0
            })

    return x_equations, y_equations


def get_variables(instructions):
    variables = set()

    for ins in instructions:
        if ins[0] == "absolute":
            variables.add(ins[1])
        elif ins[0] == "relative":
            variables.add(ins[1])
            variables.add(ins[2])
        elif ins[0] == "midpoint":
            variables.add(ins[1])
            variables.add(ins[2])
            variables.add(ins[3])

    return sorted(variables)


def build_matrix(equations, variables):
    matrix = []

    for equation in equations:
        row = []

        for variable in variables:
            row.append(equation.get(variable, 0))

        row.append(equation["result"])
        matrix.append(row)

    return matrix


def rref(matrix):
    matrix = [
        [Fraction(value) for value in row]
        for row in matrix
    ]

    num_rows = len(matrix)
    num_vars = len(matrix[0]) - 1

    pivot_columns = []
    pivot_row = 0

    for col in range(num_vars):
        selected_row = None

        for row in range(pivot_row, num_rows):
            if matrix[row][col] != 0:
                selected_row = row
                break

        if selected_row is None:
            continue

        matrix[pivot_row], matrix[selected_row] = (
            matrix[selected_row],
            matrix[pivot_row]
        )

        pivot = matrix[pivot_row][col]

        matrix[pivot_row] = [
            value / pivot
            for value in matrix[pivot_row]
        ]

        for row in range(num_rows):
            if row == pivot_row:
                continue

            multiplier = matrix[row][col]

            if multiplier == 0:
                continue

            matrix[row] = [
                matrix[row][i] -
                multiplier * matrix[pivot_row][i]
                for i in range(num_vars + 1)
            ]

        pivot_columns.append(col)
        pivot_row += 1

        if pivot_row == num_rows:
            break

    return matrix, pivot_columns


def get_unique_value(matrix, pivot_columns, variables, target):
    if target not in variables:
        return None

    target_col = variables.index(target)

    target_row = pivot_columns.index(target_col)
    row = matrix[target_row]

    return row[-1]


def format_value(value):
    if value.denominator == 1:
        return int(value)
    return value


def get_sum() -> int:
    # had to use gaussian elimination for this one
    # my part 1 traversal approach could not resolve other relationships that were unknown
    # math is the name of the game here which took me a considerably long amount of time to figure it out lol
    file_name = "input.txt"
    lines = read_from_file(file_name).splitlines()

    instructions = parse_instructions(lines)
    x_equations, y_equations = get_equations(instructions)
    variables = get_variables(instructions)

    x_matrix = build_matrix(x_equations, variables)
    y_matrix = build_matrix(y_equations, variables)

    x_matrix, x_pivots = rref(x_matrix)
    y_matrix, y_pivots = rref(y_matrix)

    target = "X"
    x = get_unique_value(x_matrix, x_pivots, variables, target)
    y = get_unique_value(y_matrix, y_pivots, variables, target)

    if x is None or y is None:
        return None

    x = format_value(x)
    y = format_value(y)

    return x, y


def main():
    print("this is brute force (kinda), it will take some time to find X")
    x, y = get_sum()
    print(x, y)


if __name__ == "__main__":
    main()