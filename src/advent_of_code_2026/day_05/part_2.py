import re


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


def sum_all_possible_numbers_with_max_digits(filename: str, max_digits: int) -> int:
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

    visited: list[int] = []
    to_visit: list[int] = [0]
    while to_visit:
        current = to_visit.pop(0)
        visited.append(current)
        for button in buttons:
            output = button.press(current)
            if output >= 10**max_digits or output in visited or output in to_visit:
                continue
            to_visit.append(output)

    return sum(visited)


if __name__ == "__main__":
    result: int = sum_all_possible_numbers_with_max_digits("inputs/day_05/input.txt", 4)
    print(f"{result}")
