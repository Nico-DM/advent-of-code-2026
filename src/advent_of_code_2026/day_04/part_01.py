from itertools import product


def match_color(barcode_color: str, instruction_color: str) -> bool:
    return barcode_color == "?" or barcode_color == instruction_color


def match(barcode: str, instructions: str) -> bool:
    if barcode == "" or instructions == "":
        return False
    return all(
        match_color(barcode[i], instructions[i % len(instructions)])
        for i in range(len(barcode))
    )


def find_matching_instructions(barcode: str) -> int:
    letters = set()
    for letter in barcode:
        if letter != "?":
            letters.add(letter)

    if not letters:
        return 1

    for length in range(1, len(barcode)):
        possible_instructions = [
            "".join(letter) for letter in product(letters, repeat=length)
        ]
        for instructions in possible_instructions:
            if match(barcode, instructions):
                return length

    return len(barcode)


def calculate_min_instructions(filename: str) -> int:
    with open(filename, "r") as file:
        barcodes: list[str] = [line.strip() for line in file]

    total = 0

    for barcode in barcodes:
        total += find_matching_instructions(barcode)

    return total


if __name__ == "__main__":
    result: int = calculate_min_instructions("inputs/day_04/input.txt")
    print(f"{result}")
