from advent_of_code_2026.day_03.part_1 import count_squares


def count_rotated_squares(filename: str, offset: int = 0) -> int:
    with open(filename, "r") as f:
        for _ in range(offset):
            line = f.readline().strip()
            while line != "":
                line = f.readline().strip()
        grid: list[list[bool]] = []
        line = f.readline().strip()
        while line != "":
            row = [char == "#" for char in line]
            grid.append(row)
            line = f.readline().strip()

    squares = 0

    for y in range(len(grid) - 1):
        if not any(grid[y]):
            continue

        all_trees_in_row = [i for i, tree in enumerate(grid[y]) if tree]

        for top in all_trees_in_row:
            rows_below = len(grid) - y - 1
            while rows_below > 1:
                for y_offset in range(1, rows_below):
                    x_offset = rows_below - y_offset
                    if top - x_offset < 0 or top + y_offset >= len(grid[y]):
                        continue

                    left = grid[y + y_offset][top - x_offset]
                    right = grid[y + x_offset][top + y_offset]
                    bottom = grid[y + x_offset + y_offset][top + y_offset - x_offset]
                    is_square = left and right and bottom
                    if is_square:
                        squares += 1
                rows_below -= 1

    return squares + count_squares(filename, offset)


if __name__ == "__main__":
    result: int = count_rotated_squares("inputs/day_03/input.txt")
    print(f"{result}")
