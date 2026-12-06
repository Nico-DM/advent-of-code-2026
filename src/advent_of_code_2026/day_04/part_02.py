def calculate_single_min_instructions(filename: str) -> int:
    with open(filename, "r") as file:
        barcode: str = "".join([line.strip() for line in file])

    if all(letter == "?" for letter in barcode):
        return 1

    for length in range(1, len(barcode)):
        groups: dict[int, set[str]] = {}
        for idx, letter in enumerate(barcode):
            if letter == "?":
                continue
            idx_modulo = idx % length
            if idx_modulo not in groups:
                groups[idx_modulo] = set()
            groups[idx_modulo].add(letter)

        if all(len(group) <= 1 for group in groups.values()):
            return length

    return len(barcode)
            


if __name__ == "__main__":
    result: int = calculate_single_min_instructions("inputs/day_04/input.txt")
    print(f"{result}")
