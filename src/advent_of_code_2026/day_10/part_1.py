from collections import deque
from itertools import groupby

PATH = "."
WALL = "#"
ROBOT = "@"
SHELTER = "S"


type Region = list[list[str]]


type Point = tuple[int, int]


def parse_file(
    filename: str,
) -> tuple[list[Region], list[list[Point]], list[list[Point]]]:
    with open(filename, "r") as file:
        lines: list[str] = file.readlines()
        stripped_lines: list[str] = [line.strip() for line in lines]
        chunks: list[list[str]] = [
            list(group)
            for k, group in groupby(stripped_lines, lambda x: x == "")
            if not k
        ]

    regions: list[Region] = []
    robots_per_region: list[list[Point]] = []
    shelters_per_region: list[list[Point]] = []
    for chunk in chunks:
        region: Region = []
        robots: list[Point] = []
        shelters: list[Point] = []
        for x, line in enumerate(chunk):
            row: list[str] = []
            for y, char in enumerate(line):
                if char == ROBOT:
                    robots.append((x, y))
                    row.append(PATH)
                elif char == SHELTER:
                    shelters.append((x, y))
                    row.append(PATH)
                else:
                    row.append(char)
            region.append(row)
        regions.append(region)
        robots_per_region.append(robots)
        shelters_per_region.append(shelters)

    return regions, robots_per_region, shelters_per_region


def find_shelter(region: Region, start: Point, shelters: list[Point]) -> int:
    rows, cols = len(region), len(region[0])
    queue = deque([(start, 0)])
    visited = [start]

    while queue:
        (x, y), steps = queue.popleft()
        if (x, y) in shelters:
            shelters.remove((x, y))
            return steps

        for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nx, ny = x + dx, y + dy
            if (
                0 <= nx <= rows
                and 0 <= ny <= cols
                and region[nx][ny] == PATH
                and (nx, ny) not in visited
            ):
                visited.append((nx, ny))
                queue.append(((nx, ny), steps + 1))

    raise RuntimeError("no shelter found")


def get_fewest_instructions(
    region: Region, robots: list[Point], shelters: list[Point]
) -> int:
    total: int = 0
    for robot in robots:
        total += find_shelter(region, robot, shelters)

    return total


def multiply_fewest_instructions(filename: str) -> int:
    regions, robots, shelters = parse_file(filename)

    total: int = 1
    for r, region in enumerate(regions):
        total *= get_fewest_instructions(region, robots[r], shelters[r])

    return total


if __name__ == "__main__":
    result: int = multiply_fewest_instructions("inputs/day_10/input.txt")
    print(result)
