from advent_of_code_2026.day_07.parser import (
    Location,
    get_coordinates_from_pool,
    parse_file,
)


def find_location(filename: str, target: str) -> tuple[int, int]:
    locations: dict[str, list[Location]] = parse_file(filename)
    return get_coordinates_from_pool(locations[target], locations, {}, [])


if __name__ == "__main__":
    result: tuple[int, int] = find_location("inputs/day_07/input.txt", "SHOVEL")
    print(f"{result[0]},{result[1]}")
