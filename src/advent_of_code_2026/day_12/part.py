from collections import deque
from dataclasses import dataclass
from heapq import heappop, heappush
from itertools import groupby

type StepsPerPath = tuple[int, int, int, int, int, int]

LEFT, RIGHT, TOP, BOTTOM = 0, 1, 2, 3
_INF = 10**30

# StepsPerPath stores the distances for these six unordered pairs of sides.
_PAIRS: tuple[tuple[int, int], ...] = (
    (LEFT, RIGHT),
    (LEFT, TOP),
    (LEFT, BOTTOM),
    (RIGHT, TOP),
    (RIGHT, BOTTOM),
    (TOP, BOTTOM),
)


def _dist(steps: StepsPerPath, a: int, b: int) -> int:
    if a == b:
        return 0
    if a > b:
        a, b = b, a
    return steps[_PAIRS.index((a, b))]


def _steps_from_matrix(matrix: list[list[int]]) -> StepsPerPath:
    return tuple(matrix[a][b] for a, b in _PAIRS)  # type: ignore[return-value]


def _combine(child_steps: list[list[StepsPerPath]], size: int) -> StepsPerPath:
    """Treat a size x size grid of child blocks as one bigger room.

    The four ports of the resulting block are the middle ports on each of its
    four sides.  Adjacent children are joined through those same ports; two
    neighbouring port cells are exactly one step apart.
    """

    middle = size // 2
    node_count = size * size * 4

    def node(row: int, col: int, port: int) -> int:
        return (row * size + col) * 4 + port

    adjacency: list[list[tuple[int, int]]] = [[] for _ in range(node_count)]

    for row in range(size):
        for col in range(size):
            steps = child_steps[row][col]

            for a in range(4):
                for b in range(4):
                    if a == b:
                        continue
                    distance = _dist(steps, a, b)
                    if distance < _INF:
                        adjacency[node(row, col, a)].append(
                            (node(row, col, b), distance)
                        )

            if col + 1 < size:
                adjacency[node(row, col, RIGHT)].append((node(row, col + 1, LEFT), 1))
                adjacency[node(row, col + 1, LEFT)].append((node(row, col, RIGHT), 1))

            if row + 1 < size:
                adjacency[node(row, col, BOTTOM)].append((node(row + 1, col, TOP), 1))
                adjacency[node(row + 1, col, TOP)].append((node(row, col, BOTTOM), 1))

    root_ports = (
        node(middle, 0, LEFT),
        node(middle, size - 1, RIGHT),
        node(0, middle, TOP),
        node(size - 1, middle, BOTTOM),
    )

    matrix = [[_INF] * 4 for _ in range(4)]
    for start_index, start in enumerate(root_ports):
        distances = [_INF] * node_count
        distances[start] = 0
        queue = [(0, start)]

        while queue:
            distance, current = heappop(queue)
            if distance != distances[current]:
                continue

            for neighbour, weight in adjacency[current]:
                candidate = distance + weight
                if candidate < distances[neighbour]:
                    distances[neighbour] = candidate
                    heappush(queue, (candidate, neighbour))

        for end_index, end in enumerate(root_ports):
            matrix[start_index][end_index] = distances[end]

    return _steps_from_matrix(matrix)


ROOMS: dict[str, "Room"] = {}
cache: dict[tuple["Room", int], StepsPerPath] = {}
_mundane_cache: dict["Room", StepsPerPath] = {}


@dataclass(eq=False)
class Room:
    recursive: list[list[str]]
    mundane: list[list[bool]]

    def _mundane_room_steps(self) -> StepsPerPath:
        """Shortest paths between the four doorways of this single room."""

        if self in _mundane_cache:
            return _mundane_cache[self]

        size = len(self.mundane)
        middle = size // 2
        ports = (
            (middle, 0),
            (middle, size - 1),
            (0, middle),
            (size - 1, middle),
        )

        matrix = [[_INF] * 4 for _ in range(4)]
        for index, (start_row, start_col) in enumerate(ports):
            distances = [[-1] * size for _ in range(size)]
            distances[start_row][start_col] = 0
            queue = deque([(start_row, start_col)])

            while queue:
                row, col = queue.popleft()
                for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    next_row, next_col = row + dr, col + dc
                    if (
                        0 <= next_row < size
                        and 0 <= next_col < size
                        and self.mundane[next_row][next_col]
                        and distances[next_row][next_col] < 0
                    ):
                        distances[next_row][next_col] = distances[row][col] + 1
                        queue.append((next_row, next_col))

            for other_index, (end_row, end_col) in enumerate(ports):
                distance = distances[end_row][end_col]
                matrix[index][other_index] = distance if distance >= 0 else _INF

        steps = _steps_from_matrix(matrix)
        _mundane_cache[self] = steps
        return steps

    def get_mundane_steps(self) -> StepsPerPath:
        """Steps for this room's template with every room deployed mundanely."""

        size = len(self.recursive)
        child_steps = [
            [
                ROOMS[self.recursive[row][col]]._mundane_room_steps()
                for col in range(size)
            ]
            for row in range(size)
        ]
        return _combine(child_steps, size)

    def get_steps(self, expansions: int) -> StepsPerPath:
        if (self, expansions) in cache:
            return cache[(self, expansions)]

        if expansions == 0:
            steps = self.get_mundane_steps()
        else:
            size = len(self.recursive)
            child_steps = [
                [
                    ROOMS[self.recursive[row][col]].get_steps(expansions - 1)
                    for col in range(size)
                ]
                for row in range(size)
            ]
            steps = _combine(child_steps, size)

        cache[(self, expansions)] = steps
        return steps


def parse_file(filename: str) -> dict[str, Room]:
    with open(filename, "r") as file:
        lines = file.readlines()
        stripped_lines: list[str] = [line.strip() for line in lines]
        chunks: list[list[str]] = [
            list(group)
            for k, group in groupby(stripped_lines, lambda x: x == "")
            if not k
        ]

    rooms: dict[str, Room] = {}
    for idx in range(0, len(chunks), 3):
        name: str = chunks[idx][0].removeprefix('Room "').removesuffix('":')
        recursive: list[list[str]] = [
            [char for char in line] for line in chunks[idx + 1]
        ]
        mundane: list[list[bool]] = [
            [char == "." for char in line] for line in chunks[idx + 2]
        ]
        rooms[name] = Room(recursive, mundane)

    ROOMS.clear()
    ROOMS.update(rooms)
    return rooms


def find_fewest_steps(filename: str, start: str, expansions: int) -> int:
    rooms: dict[str, Room] = parse_file(filename)
    cache.clear()
    _mundane_cache.clear()

    starting_room = rooms[start]
    steps = starting_room.get_steps(expansions)
    return _dist(steps, LEFT, RIGHT)


if __name__ == "__main__":
    result: int = find_fewest_steps("inputs/day_12/input.txt", "T", 8)
    print(result)
