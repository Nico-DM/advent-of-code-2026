import re
from dataclasses import dataclass
from types import LambdaType


@dataclass
class Instruction:
    x: int
    operator: LambdaType
    condition: LambdaType

    def apply(self, acc: int):
        return self.operator(acc, self.x) if self.condition(acc) else acc


def parse_instruction(line: str) -> Instruction:
    match = re.search(
        r"acc = (acc|-?\d+) (\+|-) (acc|-?\d+)(?: if acc (<|>) (-?\d+))?", line
    )
    if match:
        groups = match.groups()
        if groups[1] == "+":
            operator = lambda acc, x: acc + x
            x = int(groups[2])
        else:
            operator = lambda acc, x: x - acc
            x = int(groups[0])

        if groups[3] == "<":
            condition = lambda acc: acc < int(groups[4])
        elif groups[3] == ">":
            condition = lambda acc: acc > int(groups[4])
        else:
            condition = lambda acc: True

        return Instruction(x, operator, condition)

    raise RuntimeWarning("cannot parse instruction")


def find_location(filename: str, id: int) -> int:
    with open(filename, "r") as file:
        lines: list[str] = file.readlines()

    instructions: list[Instruction] = []
    for line in lines:
        instructions.append(parse_instruction(line.strip()))

    location: int = id
    for instruction in instructions:
        location = instruction.apply(location)

    return location


if __name__ == "__main__":
    result: int = find_location("inputs/day_11/input.txt", 2026)
    print(result)
