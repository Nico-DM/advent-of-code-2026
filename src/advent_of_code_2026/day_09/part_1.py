import copy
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
    board: Board = copy.deepcopy(initial_board)
    changed = True
    while changed:
        changed = False
        temp_board: Board = copy.deepcopy(board)
        for row in board:
            for tile in row:
                if tile.exits == TileType.DAMAGED:
                    print(tile.x, tile.y)
                    top_down = (
                        board[tile.x - 1][tile.y].exits[Exit.DOWN]
                        if tile.x > 0
                        else False
                    )
                    bottom_up = (
                        board[tile.x + 1][tile.y].exits[Exit.UP]
                        if tile.x < len(board) - 1
                        else False
                    )
                    front_right = (
                        board[tile.x][tile.y - 1].exits[Exit.RIGHT]
                        if tile.y > 0
                        else False
                    )
                    end_left = (
                        board[tile.x][tile.y + 1].exits[Exit.LEFT]
                        if tile.y < len(board) - 1
                        else False
                    )

                    defined_exits: TileExits = (
                        top_down,
                        bottom_up,
                        front_right,
                        end_left,
                    )
                    print(defined_exits)
                    if len([exit for exit in defined_exits if exit == True]) == 2:
                        exits = (
                            defined_exits[Exit.UP]
                            if defined_exits[Exit.UP] is not None
                            else False,
                            defined_exits[Exit.DOWN]
                            if defined_exits[Exit.DOWN] is not None
                            else False,
                            defined_exits[Exit.LEFT]
                            if defined_exits[Exit.LEFT] is not None
                            else False,
                            defined_exits[Exit.RIGHT]
                            if defined_exits[Exit.RIGHT] is not None
                            else False,
                        )
                        falsed_tile: Tile = Tile(tile.x, tile.y, exits)
                        print(falsed_tile)
                        temp_board[tile.x][tile.y] = falsed_tile
                        changed = True
                        print_board(temp_board)
                        continue

                    if len([exit for exit in defined_exits if exit == False]) == 2:
                        exits = (
                            defined_exits[Exit.UP]
                            if defined_exits[Exit.UP] is not None
                            else True,
                            defined_exits[Exit.DOWN]
                            if defined_exits[Exit.DOWN] is not None
                            else True,
                            defined_exits[Exit.LEFT]
                            if defined_exits[Exit.LEFT] is not None
                            else True,
                            defined_exits[Exit.RIGHT]
                            if defined_exits[Exit.RIGHT] is not None
                            else True,
                        )
                        trued_tile: Tile = Tile(tile.x, tile.y, exits)
                        print(trued_tile)
                        temp_board[tile.x][tile.y] = trued_tile
                        changed = True
                        print_board(temp_board)
                        continue

                    if (
                        len([exit for exit in defined_exits if exit == True]) > 2
                        or len([exit for exit in defined_exits if exit == False]) > 2
                    ):
                        raise RuntimeError("impossible trace")

        board = copy.deepcopy(temp_board)
        print("--- copy ---\n")

    return board


def print_board(board: Board):
    for row in board:
        for tile in row:
            print(TYPE_TO_CHARACTER[tile.exits], end="")
        print()
    print()


def sum_time(board: Board) -> int:
    return sum(tile.get_cost() for row in board for tile in row)


def get_total_print_time(filename: str, offset: int = 0) -> int:
    initial_board: Board = parse_file(filename, offset)

    final_board: Board = fill_board(initial_board)

    microseconds: int = sum_time(final_board)
    return microseconds


if __name__ == "__main__":
    result: int = get_total_print_time("inputs/day_09/input.txt")
    print(f"{result}")
