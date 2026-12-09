from math import isqrt


def get_character(seed: str, position: int) -> str:
    while position > len(seed):
        distance = position - len(seed)
        step = (isqrt(1 + 8 * distance) - 1) // 2
        if step * (step + 1) // 2 < distance:
            step += 1

        previous_length = len(seed) + (step - 1) * step // 2
        position = 2 * step - (position - previous_length)

    return seed[position - 1]


def generate_long_password(filename: str) -> str:
    with open(filename, "r") as file:
        seed: str = file.readline().strip().removeprefix("Seed: ")
        start: int = int(file.readline().strip().removeprefix("Password start: "))
        length: int = int(file.readline().strip().removeprefix("Password length: "))

    actual_start = start + 100000000000000
    password = ""
    for position in range(actual_start, actual_start + length):
        password += get_character(seed, position)

    return password


if __name__ == "__main__":
    result: str = generate_long_password("inputs/day_08/input.txt")
    print(f"{result}")
