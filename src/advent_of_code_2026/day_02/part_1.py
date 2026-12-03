SEQUENCE = "roygbv"


def get_total_distance(filename: str, offset: int = 0) -> int:
    with open(filename, "r") as f:
        lines: list[str] = f.readlines()
        program: str = lines[offset].strip()

    distance = 0
    current = "r"
    for color in program:
        start = SEQUENCE.index(current)
        end = SEQUENCE.index(color)
        if end <= start:
            end += len(SEQUENCE)
        distance += end - start
        current = color

    return distance


if __name__ == "__main__":
    result: int = get_total_distance("inputs/day_02/input.txt")
    print(f"{result}")
