from collections import deque
from heapq import heappop, heappush
from itertools import groupby

PATH = "."
WALL = "#"
ROBOT = "@"
SHELTER = "S"

DIRECTIONS = {
    "U": (-1, 0),
    "D": (1, 0),
    "L": (0, -1),
    "R": (0, 1),
}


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


def distances_to_shelters(region: Region, shelters: list[Point]) -> list[list[int]]:
    rows, cols = len(region), len(region[0])
    distances: list[list[int]] = [[-1] * cols for _ in range(rows)]
    queue: deque[Point] = deque()

    for shelter in shelters:
        x, y = shelter
        distances[x][y] = 0
        queue.append(shelter)

    while queue:
        x, y = queue.popleft()
        for dx, dy in DIRECTIONS.values():
            nx, ny = x + dx, y + dy
            if (
                0 <= nx < rows
                and 0 <= ny < cols
                and region[nx][ny] == PATH
                and distances[nx][ny] == -1
            ):
                distances[nx][ny] = distances[x][y] + 1
                queue.append((nx, ny))

    return distances


def get_fewest_instructions(
    region: Region, robots: list[Point], shelters: list[Point]
) -> int:
    initial_state = tuple(robots)
    distances = distances_to_shelters(region, shelters)

    def heuristic(state: tuple[Point, ...]) -> int:
        result = 0
        for x, y in state:
            distance = distances[x][y]
            if distance == -1:
                return -1
            result = max(result, distance)
        return result

    start_heuristic = heuristic(initial_state)
    if start_heuristic == -1:
        raise RuntimeError("no combination for all shelters found")

    # Heap entries are (estimated total cost, negative moves so far, state).
    # Preferring more moves on ties makes A* dive towards the goal.
    queue = [(start_heuristic, 0, initial_state)]
    best_cost = {initial_state: 0}

    while queue:
        estimated_cost, negative_moves, state = heappop(queue)
        moves = -negative_moves

        if moves != best_cost.get(state):
            continue
        if estimated_cost == moves:
            return moves

        for dx, dy in DIRECTIONS.values():
            next_state = []
            for x, y in state:
                nx, ny = x + dx, y + dy
                if region[nx][ny] == PATH:
                    next_state.append((nx, ny))
                else:
                    next_state.append((x, y))

            candidate = tuple(next_state)
            next_moves = moves + 1
            previous_moves = best_cost.get(candidate)
            if previous_moves is not None and previous_moves <= next_moves:
                continue

            candidate_heuristic = heuristic(candidate)
            if candidate_heuristic == -1:
                continue

            best_cost[candidate] = next_moves
            heappush(
                queue,
                (
                    next_moves + candidate_heuristic,
                    -next_moves,
                    candidate,
                ),
            )

    raise RuntimeError("no combination for all shelters found")


def multiply_fewest_instructions_broadcast(filename: str) -> int:
    regions, robots, shelters = parse_file(filename)

    total: int = 1
    for r, region in enumerate(regions):
        total *= get_fewest_instructions(region, robots[r], shelters[r])

    return total


if __name__ == "__main__":
    result: int = multiply_fewest_instructions_broadcast("inputs/day_10/input.txt")
    print(result)
