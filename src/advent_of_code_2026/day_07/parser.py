import re
from fractions import Fraction

Equation = tuple[dict[str, Fraction], Fraction, Fraction]
Row = tuple[dict[str, Fraction], Fraction, Fraction, str]


class Location:
    REGEX = r""

    def __init__(
        self, x: int = 0, y: int = 0, origin: str = "", other_origin: str = ""
    ) -> None:
        self.x = x
        self.y = y
        self.origin = origin
        self.other_origin = other_origin

    def equation(self, target: str) -> Equation:
        raise NotImplementedError

    def __eq__(self, value: object, /) -> bool:
        return (
            isinstance(value, Location)
            and self.x == value.x
            and self.y == value.y
            and self.origin == value.origin
            and self.other_origin == value.other_origin
        )

    def __repr__(self) -> str:
        return ""


class Absolute(Location):
    REGEX = r"(?P<target>.+) is at (?P<x>\d+),(?P<y>\d+)"

    def equation(self, target: str) -> Equation:
        return {target: Fraction(1)}, Fraction(self.x), Fraction(self.y)

    def __repr__(self) -> str:
        return f"is at {self.x},{self.y}"


class Relative(Location):
    REGEX = (
        r"(?P<target>.+) is (?P<x>(?:\+|-)\d+),(?P<y>(?:\+|-)\d+) from (?P<origin>.+)"
    )

    def equation(self, target: str) -> Equation:
        return (
            {target: Fraction(1), self.origin: Fraction(-1)},
            Fraction(self.x),
            Fraction(self.y),
        )

    def __repr__(self) -> str:
        return f"is {self.x},{self.y} from {self.origin}"


class Between(Location):
    REGEX = r"(?P<target>.+) is between (?P<origin>.+) and (?P<other_origin>.+)"

    def equation(self, target: str) -> Equation:
        return (
            {
                target: Fraction(2),
                self.origin: Fraction(-1),
                self.other_origin: Fraction(-1),
            },
            Fraction(0),
            Fraction(0),
        )

    def __repr__(self) -> str:
        return f"is between {self.origin} and {self.other_origin}"


def _reduce_equations(equations: list[Equation]) -> list[Row]:
    """Reduce the coordinate constraints to reduced row echelon form."""

    rows: list[Row] = []

    for coefficients, x, y in equations:
        coefficients = dict(coefficients)

        for row_coefficients, row_x, row_y, pivot in rows:
            factor = coefficients.get(pivot)
            if factor is None:
                continue
            for name, value in row_coefficients.items():
                coefficients[name] = (
                    coefficients.get(name, Fraction(0)) - factor * value
                )
            x -= factor * row_x
            y -= factor * row_y

        coefficients = {
            name: value for name, value in coefficients.items() if value != 0
        }
        if not coefficients:
            if x != 0 or y != 0:
                raise ValueError("Inconsistent location constraints")
            continue

        pivot = min(coefficients)
        factor = coefficients[pivot]
        coefficients = {name: value / factor for name, value in coefficients.items()}
        x /= factor
        y /= factor
        rows.append((coefficients, x, y, pivot))

    for index in range(len(rows) - 1, -1, -1):
        coefficients, x, y, pivot = rows[index]

        for earlier in range(index):
            row_coefficients, row_x, row_y, row_pivot = rows[earlier]
            factor = row_coefficients.get(pivot)
            if factor is None:
                continue

            for name, value in coefficients.items():
                row_coefficients[name] = (
                    row_coefficients.get(name, Fraction(0)) - factor * value
                )
            row_x -= factor * x
            row_y -= factor * y
            rows[earlier] = (
                {name: value for name, value in row_coefficients.items() if value != 0},
                row_x,
                row_y,
                row_pivot,
            )

    return rows


def find_coordinates(
    locations: dict[str, list[Location]], target: str
) -> tuple[int, int]:
    """Solve all location constraints and return the target's coordinates."""

    equations = [
        location.equation(name) for name, pool in locations.items() for location in pool
    ]
    rows = _reduce_equations(equations)

    for coefficients, x, y, pivot in rows:
        if pivot != target:
            continue
        if set(coefficients) != {target}:
            raise ValueError(f"Coordinates for {target!r} are not uniquely determined")
        if x.denominator != 1 or y.denominator != 1:
            raise ValueError(f"Coordinates for {target!r} are not integers")
        return int(x), int(y)

    raise ValueError(f"Coordinates for {target!r} are not determined")


def parse_file(filename: str) -> dict[str, list[Location]]:
    with open(filename, "r") as file:
        lines: list[str] = file.readlines()

    locations: dict[str, list[Location]] = {}
    for line in lines:
        for Type in [Absolute, Relative, Between]:
            match = re.search(Type.REGEX, line.strip())
            if match:
                groups = match.groupdict()
                target = groups["target"]
                location = Type(
                    int(groups.get("x", "0")),
                    int(groups.get("y", "0")),
                    groups.get("origin", ""),
                    groups.get("other_origin", ""),
                )
                locations.setdefault(target, []).append(location)
                break

    return locations
