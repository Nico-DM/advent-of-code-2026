from functools import reduce


def multiply_most_common(filename: str, amount: int) -> int:
    with open(filename, "r") as f:
        ids: list[str] = f.readlines()

    counts: dict[str, int] = {}
    for id in ids:
        if id not in counts:
            counts[id] = 1
        else:
            counts[id] += 1

    sorted_highest: list[tuple[str, int]] = sorted(
        counts.items(), key=lambda x: x[1], reverse=True
    )

    return reduce(lambda x, y: x * int(y[0]), sorted_highest[:amount], 1)


if __name__ == "__main__":
    result: int = multiply_most_common("inputs/day_01/input.txt", 3)
    print(f"{result}")
