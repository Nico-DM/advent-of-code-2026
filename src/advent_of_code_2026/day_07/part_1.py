from advent_of_code_2026.day_07.parser import (
    Location,
    find_coordinates,
    parse_file,
)


def find_location(filename: str, target: str) -> tuple[int, int]:
    locations: dict[str, list[Location]] = parse_file(filename)
    return find_coordinates(locations, target)


if __name__ == "__main__":
    result: tuple[int, int] = find_location("inputs/day_07/input.txt", "SHOVEL")
    print(f"{result[0]},{result[1]}")
