def generate_password(filename: str) -> str:
    with open(filename, "r") as file:
        seed: str = file.readline().strip().removeprefix("Seed: ")
        start: int = int(file.readline().strip().removeprefix("Password start: "))
        length: int = int(file.readline().strip().removeprefix("Password length: "))

    extended: list[str] = [char for char in seed]
    step: int = 0
    while len(extended) < start + length - 1:
        step += 1
        selected = extended[step - 1:step * 2 - 1]
        selected.reverse()
        extended += selected

    password = extended[start - 1:start - 1 + length]
    return "".join(password)


if __name__ == "__main__":
    result: str = generate_password("inputs/day_08/input.txt")
    print(f"{result}")
