def read_from_file(file_name: str) -> str:
    with open(file_name, "r") as file:
        line = file.read()

    return line

# At this point, idc if i don't put type hints anymore

def get_numbers_to_list(lines):
    lst = []

    for line in lines:
        lst.append(int(line))

    return lst


def get_most_common(nums: list[int]):

    freq_dict = {}
    for num in nums:
        if num in freq_dict:
            freq_dict[num] += 1
        else:
            freq_dict[num] = 1

    most_common = {k: v for k, v in sorted(freq_dict.items(), key=lambda item: item[1], reverse=True)}

    return most_common


def get_sum() -> int:
    file_name = "input.txt"
    lines = read_from_file(file_name).split("\n")

    nums = get_numbers_to_list(lines)
    most_common = get_most_common(nums)
    list_most_common = list(most_common)
    freq = 3
    total = 1

    for i in range(freq):
        total *= list_most_common[i]

    return total


def main() -> None:
    sum = get_sum()
    print(sum)


if __name__ == "__main__":
    main()
