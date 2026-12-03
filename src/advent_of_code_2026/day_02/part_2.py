OPTIMAL_ORDER = "rvbgyo"


def get_max_distance(filename: str, offset: int = 0) -> int:
    with open(filename, "r") as f:
        lines: list[str] = f.readlines()
        program: str = lines[offset].strip()

    counts = {}
    for color in program:
        if color not in counts:
            counts[color] = 1
        else:
            counts[color] += 1

    distance = 0
    current = "r"
    for color in OPTIMAL_ORDER:
        if color in counts:
            start = OPTIMAL_ORDER.index(current)
            end = OPTIMAL_ORDER.index(color)
            distance += counts[color] * 6 - end + start
            current = color

    return distance


if __name__ == "__main__":
    result: int = get_max_distance("inputs/day_02/input.txt")
    print(f"{result}")
