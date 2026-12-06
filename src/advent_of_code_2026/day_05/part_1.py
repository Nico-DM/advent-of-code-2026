import re
from itertools import product


class Button:
    REGEX = r""

    def __init__(self, A: int = 0, B: int = 0) -> None:
        self.A: int = A
        self.B: int = B

    def press(self, input: int) -> int:
        return input


class Append(Button):
    REGEX = r"(?P<A>\d+)"

    def press(self, input: int) -> int:
        return input * 10 + self.A

    def __repr__(self) -> str:
        return f"[{self.A}]"


class Multiply(Button):
    REGEX = r"\*(?P<A>\d+)"

    def press(self, input: int) -> int:
        return input * self.A

    def __repr__(self) -> str:
        return f"[*{self.A}]"


class Divide(Button):
    REGEX = r"/(?P<A>\d+)"

    def press(self, input: int) -> int:
        return input // self.A

    def __repr__(self) -> str:
        return f"[/{self.A}]"


class Replace(Button):
    REGEX = r"(?P<A>\d+)->(?P<B>\d+)"

    def press(self, input: int) -> int:
        return int(str(input).replace(str(self.A), str(self.B)))

    def __repr__(self) -> str:
        return f"[{self.A}->{self.B}]"


class Octal(Button):
    REGEX = r"oct"

    def press(self, input: int) -> int:
        return int(oct(input).removeprefix("0o"))

    def __repr__(self) -> str:
        return "[oct]"


class Backspace(Button):
    REGEX = r"bksp"

    def press(self, input: int) -> int:
        return input // 10

    def __repr__(self) -> str:
        return "[bksp]"


def match_button(button_str: str, regex: str) -> re.Match[str] | None:
    return re.search(r"\[" + regex + r"\]", button_str)


def sum_all_possible_numbers(filename: str, max_keypresses: int) -> int:
    with open(filename, "r") as file:
        button_strs: list[str] = file.readline().split()

    buttons = set()
    for button_str in button_strs:
        for Type in [Append, Multiply, Divide, Replace, Octal, Backspace]:
            match = match_button(button_str, Type.REGEX)
            if match:
                groups = match.groupdict()
                buttons.add(
                    Type(
                        int(groups["A"]) if "A" in groups else 0,
                        int(groups["B"]) if "B" in groups else 0,
                    )
                )
                break

    possible_numbers: set[int] = {0}

    for i in range(max_keypresses):
        sequences = product(buttons, repeat=i + 1)
        for sequence in sequences:
            output = 0
            for button in sequence:
                output = button.press(output)
            possible_numbers.add(output)

    return sum(possible_numbers)


if __name__ == "__main__":
    result: int = sum_all_possible_numbers("inputs/day_05/input.txt", 3)
    print(f"{result}")
