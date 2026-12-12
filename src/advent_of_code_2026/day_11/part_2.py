import re
from dataclasses import dataclass

# An inclusive range of integers, stored as (low, high).
Interval = tuple[int, int]


def merge_intervals(intervals: list[Interval]) -> list[Interval]:
    if not intervals:
        return []

    intervals.sort()
    merged: list[Interval] = [intervals[0]]
    for low, high in intervals[1:]:
        last_low, last_high = merged[-1]
        if low <= last_high + 1:
            merged[-1] = (last_low, max(last_high, high))
        else:
            merged.append((low, high))

    return merged


@dataclass
class Instruction:
    x: int
    invert: bool
    comparison: str | None
    y: int

    def apply(self, intervals: list[Interval]) -> list[Interval]:
        possible_inputs: list[Interval] = []
        for low, high in intervals:
            # Branch where the operation was applied. Inverting the operation
            # maps the output range back to an input range (and reverses it
            # when the operation is "x - acc").
            if self.invert:
                applied_low, applied_high = self.x - high, self.x - low
            else:
                applied_low, applied_high = low - self.x, high - self.x

            # Keep only inputs for which the condition holds.
            if self.comparison == "<":
                applied_high = min(applied_high, self.y - 1)
            elif self.comparison == ">":
                applied_low = max(applied_low, self.y + 1)

            if applied_low <= applied_high:
                possible_inputs.append((applied_low, applied_high))

            # Branch where the condition failed, so the operation was skipped
            # and the input equals the output.
            skipped_low, skipped_high = low, high
            if self.comparison == "<":
                skipped_low = max(skipped_low, self.y)
            elif self.comparison == ">":
                skipped_high = min(skipped_high, self.y)
            else:
                continue

            if skipped_low <= skipped_high:
                possible_inputs.append((skipped_low, skipped_high))

        return merge_intervals(possible_inputs)


def parse_instruction(line: str) -> Instruction:
    match = re.search(
        r"acc = (acc|-?\d+) (\+|-) (acc|-?\d+)(?: if acc (<|>) (-?\d+))?", line
    )
    if match:
        groups = match.groups()
        invert = groups[1] == "-"
        x = int(groups[0]) if invert else int(groups[2])

        comparison = groups[3]
        y = int(groups[4]) if comparison else 0

        return Instruction(x, invert, comparison, y)

    raise RuntimeWarning("cannot parse instruction")


def count_all_locations(filename: str, id: int) -> int:
    with open(filename, "r") as file:
        lines: list[str] = file.readlines()

    instructions: list[Instruction] = []
    for line in lines:
        instructions.append(parse_instruction(line.strip()))

    locations: list[Interval] = [(id, id)]
    for instruction in reversed(instructions):
        locations = instruction.apply(locations)

    return sum(high - low + 1 for low, high in locations)


if __name__ == "__main__":
    result: int = count_all_locations("inputs/day_11/input.txt", 2026)
    print(result)
