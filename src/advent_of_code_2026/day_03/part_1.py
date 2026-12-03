def count_squares(filename: str, offset: int = 0) -> int:
    with open(filename, "r") as f:
        for _ in range(offset):
            line = f.readline().strip()
            while line != "":
                line = f.readline().strip()
        grid: list[str] = []
        line = f.readline().strip()
        while line != "":
            grid.append(line)
            line = f.readline().strip()

    squares = 0
    for y1, row1 in enumerate(grid):
        for x1, space1 in enumerate(row1):
            if space1 == "#":
                subgrid = grid[y1 + 1 :]
                for y2, row2 in enumerate(subgrid):
                    subrow = row2[x1 + 1 :]
                    for x2, space2 in enumerate(subrow):
                        if space2 == "#":
                            actual_x2 = x1 + x2 + 1
                            if row1[actual_x2] == "#" and row2[x1] == "#":
                                actual_y2 = y1 + y2 + 1
                                width = actual_x2 - x1
                                height = actual_y2 - y1
                                if width == height:
                                    squares += 1

    return squares


if __name__ == "__main__":
    result: int = count_squares("inputs/day_03/input.txt")
    print(f"{result}")
