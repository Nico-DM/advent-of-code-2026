from collections import deque
from dataclasses import dataclass

type TileExits = tuple[
    bool | None,  # UP
    bool | None,  # DOWN
    bool | None,  # LEFT
    bool | None,  # RIGHT
]


class Exit:
    UP = 0
    DOWN = 1
    LEFT = 2
    RIGHT = 3


type Board = list[list[Tile]]


class TileType:
    OBSTRUCTION: TileExits = (False, False, False, False)
    DAMAGED: TileExits = (None, None, None, None)
    VERTICAL: TileExits = (True, True, False, False)
    HORIZONTAL: TileExits = (False, False, True, True)
    CORNER_F: TileExits = (False, True, False, True)
    CORNER_7: TileExits = (False, True, True, False)
    CORNER_L: TileExits = (True, False, False, True)
    CORNER_J: TileExits = (True, False, True, False)


BASE_TIME: dict[TileExits, int] = {
    TileType.OBSTRUCTION: 0,
    TileType.DAMAGED: 0,
    TileType.VERTICAL: 2,
    TileType.HORIZONTAL: 3,
    TileType.CORNER_F: 5,
    TileType.CORNER_7: 7,
    TileType.CORNER_L: 11,
    TileType.CORNER_J: 13,
}


TYPE_TO_CHARACTER: dict[TileExits, str] = {
    TileType.OBSTRUCTION: "#",
    TileType.DAMAGED: ".",
    TileType.VERTICAL: "|",
    TileType.HORIZONTAL: "-",
    TileType.CORNER_F: "F",
    TileType.CORNER_7: "7",
    TileType.CORNER_L: "L",
    TileType.CORNER_J: "J",
}


CHARACTER_TO_TYPE: dict[str, TileExits] = {
    "#": TileType.OBSTRUCTION,
    ".": TileType.DAMAGED,
    "|": TileType.VERTICAL,
    "-": TileType.HORIZONTAL,
    "F": TileType.CORNER_F,
    "7": TileType.CORNER_7,
    "L": TileType.CORNER_L,
    "J": TileType.CORNER_J,
}


DIRECTION_VECTORS: tuple[tuple[int, int], ...] = (
    (-1, 0),  # UP
    (1, 0),  # DOWN
    (0, -1),  # LEFT
    (0, 1),  # RIGHT
)

UNKNOWN = -1
OFF = 0
ON = 1


@dataclass
class Tile:
    x: int
    y: int
    exits: TileExits

    def get_cost(self) -> int:
        if self.exits in BASE_TIME:
            position_factor: int = 1 + self.x + self.y * 1000
            return BASE_TIME[self.exits] * position_factor
        raise RuntimeError("nonexistant trace")


def parse_file(filename: str, offset: int) -> Board:
    with open(filename, "r") as f:
        for _ in range(offset):
            line = f.readline().strip()
            while line != "":
                line = f.readline().strip()
        sketch: list[str] = []
        line = f.readline().strip()
        while line != "":
            sketch.append(line)
            line = f.readline().strip()

    board: Board = []
    for x, line in enumerate(sketch):
        row = []
        for y, char in enumerate(line):
            exits = CHARACTER_TO_TYPE[char]
            row.append(Tile(x, y, exits))

        board.append(row)

    return board


def fill_board(initial_board: Board) -> Board:
    height = len(initial_board)
    width = len(initial_board[0])

    # Each cell has four possible connections.  An undirected edge is shared
    # between two cells (or is absent on the board boundary).
    cell_edges: list[list[list[int | None]]] = [
        [[None, None, None, None] for _ in range(width)]
        for _ in range(height)
    ]
    edge_cells: list[tuple[int, int]] = []
    edge_state: list[int] = []
    edge_id_by_cells: dict[tuple[int, int], int] = {}

    for x in range(height):
        for y in range(width):
            for direction, (dx, dy) in enumerate(DIRECTION_VECTORS):
                nx, ny = x + dx, y + dy
                if not (0 <= nx < height and 0 <= ny < width):
                    continue

                first = x * width + y
                second = nx * width + ny
                key = (first, second) if first < second else (second, first)

                edge_id = edge_id_by_cells.get(key)
                if edge_id is None:
                    edge_id = len(edge_cells)
                    edge_id_by_cells[key] = edge_id
                    edge_cells.append(key)
                    edge_state.append(UNKNOWN)

                cell_edges[x][y][direction] = edge_id

    total_traces = sum(
        1
        for row in initial_board
        for tile in row
        if tile.exits != TileType.OBSTRUCTION
    )

    if total_traces == 0:
        return initial_board

    # Union-find tracks which traces are already connected through selected
    # edges, so that a loop can only close when it contains every trace.
    parent = list(range(height * width))
    component_size = [1] * (height * width)

    def find(cell: int) -> int:
        while parent[cell] != cell:
            parent[cell] = parent[parent[cell]]
            cell = parent[cell]
        return cell

    def union(first: int, second: int) -> bool:
        first_root = find(first)
        second_root = find(second)
        if first_root == second_root:
            return False

        if component_size[first_root] < component_size[second_root]:
            first_root, second_root = second_root, first_root

        parent[second_root] = first_root
        component_size[first_root] += component_size[second_root]
        return True

    queue: deque[int] = deque()
    in_queue = [False] * (height * width)

    def enqueue(cell: int) -> None:
        if initial_board[cell // width][cell % width].exits == TileType.OBSTRUCTION:
            return
        if not in_queue[cell]:
            in_queue[cell] = True
            queue.append(cell)

    def force_edge(edge_id: int, value: int) -> bool:
        current = edge_state[edge_id]
        if current == value:
            return False
        if current != UNKNOWN:
            raise RuntimeError("conflicting trace connections")

        edge_state[edge_id] = value
        first, second = edge_cells[edge_id]
        enqueue(first)
        enqueue(second)

        if value == ON:
            first_root = find(first)
            second_root = find(second)
            if first_root == second_root:
                if component_size[first_root] != total_traces:
                    raise RuntimeError(
                        "a closed loop formed before every trace was included"
                    )
            else:
                union(first_root, second_root)

        return True

    # Seed the edge states with every known trace and obstruction.
    for x in range(height):
        for y in range(width):
            tile = initial_board[x][y]

            if tile.exits == TileType.DAMAGED:
                continue

            for direction in range(4):
                edge_id = cell_edges[x][y][direction]

                if tile.exits == TileType.OBSTRUCTION:
                    if edge_id is not None:
                        force_edge(edge_id, OFF)
                    continue

                connected = bool(tile.exits[direction])
                if edge_id is None:
                    if connected:
                        raise RuntimeError("a trace points outside the board")
                    continue

                force_edge(edge_id, ON if connected else OFF)

    # Damaged cells on a corner have only two possible connections, so they
    # must be visited even when none of their edges are decided yet.
    for x in range(height):
        for y in range(width):
            if initial_board[x][y].exits != TileType.OBSTRUCTION:
                enqueue(x * width + y)

    # Resolve forced connections, then use the union-find to reject edges that
    # would close a smaller loop.
    while True:
        while queue:
            cell = queue.popleft()
            in_queue[cell] = False
            x, y = divmod(cell, width)

            if initial_board[x][y].exits == TileType.OBSTRUCTION:
                continue

            incident_edges = [
                edge_id for edge_id in cell_edges[x][y] if edge_id is not None
            ]
            connected_count = sum(
                1 for edge_id in incident_edges if edge_state[edge_id] == ON
            )
            undecided_edges = [
                edge_id
                for edge_id in incident_edges
                if edge_state[edge_id] == UNKNOWN
            ]

            if connected_count > 2 or connected_count + len(undecided_edges) < 2:
                raise RuntimeError("impossible trace layout")

            if not undecided_edges:
                continue

            if connected_count == 2:
                for edge_id in undecided_edges:
                    force_edge(edge_id, OFF)
            elif connected_count + len(undecided_edges) == 2:
                for edge_id in undecided_edges:
                    force_edge(edge_id, ON)

        changed = False
        for edge_id, state in enumerate(edge_state):
            if state != UNKNOWN:
                continue

            first, second = edge_cells[edge_id]
            first_root = find(first)
            second_root = find(second)

            if (
                first_root == second_root
                and component_size[first_root] != total_traces
            ):
                force_edge(edge_id, OFF)
                changed = True

        if not changed and not queue:
            break

    final_board: Board = []
    for x in range(height):
        row: list[Tile] = []
        for y in range(width):
            if initial_board[x][y].exits == TileType.OBSTRUCTION:
                row.append(Tile(x, y, TileType.OBSTRUCTION))
                continue

            values: list[bool] = []
            for direction in range(4):
                edge_id = cell_edges[x][y][direction]
                if edge_id is None:
                    values.append(False)
                elif edge_state[edge_id] == ON:
                    values.append(True)
                elif edge_state[edge_id] == OFF:
                    values.append(False)
                else:
                    raise RuntimeError(
                        f"not every damaged trace was resolved at {(x, y)}: "
                        f"{[edge_state[edge_id] for edge_id in cell_edges[x][y] if edge_id is not None]}"
                    )

            exits: TileExits = (values[0], values[1], values[2], values[3])
            if sum(1 for value in exits if value) != 2:
                raise RuntimeError("trace does not have exactly two connections")
            if exits not in BASE_TIME:
                raise RuntimeError("invalid trace")

            row.append(Tile(x, y, exits))
        final_board.append(row)

    trace_roots = {
        find(x * width + y)
        for x in range(height)
        for y in range(width)
        if initial_board[x][y].exits != TileType.OBSTRUCTION
    }
    if len(trace_roots) != 1:
        raise RuntimeError("traces do not form a single closed loop")

    return final_board


def sum_time(board: Board) -> int:
    return sum(tile.get_cost() for row in board for tile in row)


def get_total_connected_print_time(filename: str, offset: int = 0) -> int:
    initial_board: Board = parse_file(filename, offset)

    final_board: Board = fill_board(initial_board)

    microseconds: int = sum_time(final_board)
    return microseconds


if __name__ == "__main__":
    result: int = get_total_connected_print_time("inputs/day_09/input.txt")
    print(f"{result}")
