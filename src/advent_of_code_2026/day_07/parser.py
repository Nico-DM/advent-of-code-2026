import re


class Location:
    REGEX = r""

    def __init__(
        self, x: int = 0, y: int = 0, origin: str = "", other_origin: str = ""
    ) -> None:
        self.x = x
        self.y = y
        self.origin = origin
        self.other_origin = other_origin

    def get_coordinates(self, locations, cache, visited) -> tuple[int, int] | None:
        return 0, 0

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


def get_coordinates_from_pool(
    pool: list[Location],
    locations: dict[str, list[Location]],
    cache: dict[str, tuple[int, int]],
    visited: list[Location]
) -> tuple[int, int]:
    absolutes = [location for location in pool if isinstance(location, Absolute)]
    if absolutes:
        absolute_candidate = absolutes.pop()
        return absolute_candidate.get_coordinates(locations, cache, visited)

    while pool:
        candidate = pool.pop()
        coordinates: tuple[int, int] | None = candidate.get_coordinates(locations, cache, visited)
        if coordinates:
            return coordinates

    raise RuntimeError("did not find valid path")


class Absolute(Location):
    REGEX = r"(?P<target>.+) is at (?P<x>\d+),(?P<y>\d+)"

    def get_coordinates(
        self, locations: dict[str, list[Location]], cache: dict[str, tuple[int, int]], visited: list[Location]
    ) -> tuple[int, int]:
        return self.x, self.y

    def __repr__(self) -> str:
        return f"is at {self.x},{self.y}"


class Relative(Location):
    REGEX = (
        r"(?P<target>.+) is (?P<x>(?:\+|-)\d+),(?P<y>(?:\+|-)\d+) from (?P<origin>.+)"
    )

    def get_coordinates(
        self, locations: dict[str, list[Location]], cache: dict[str, tuple[int, int]], visited: list[Location]
    ) -> tuple[int, int] | None:
        if self.origin in cache:
            origin_x, origin_y = cache[self.origin]
        elif self.origin in visited:
            return None
        else:
            visited.append(self)
            origin_x, origin_y = get_coordinates_from_pool(
                locations[self.origin], locations, cache, visited
            )
            cache[self.origin] = (origin_x, origin_y)
        return origin_x + self.x, origin_y + self.y

    def __repr__(self) -> str:
        return f"is {self.x},{self.y} from {self.origin}"


class Between(Location):
    REGEX = r"(?P<target>.+) is between (?P<origin>.+) and (?P<other_origin>.+)"

    def get_coordinates(
        self, locations: dict[str, list[Location]], cache: dict[str, tuple[int, int]], visited: list[Location]
    ) -> tuple[int, int] | None:
        if self.origin in cache:
            x1, y1 = cache[self.origin]
        elif self.origin in visited:
            return None
        else:
            visited.append(self)
            x1, y1 = get_coordinates_from_pool(
                locations[self.origin], locations, cache, visited
            )
            cache[self.origin] = (x1, y1)

        if self.other_origin in cache:
            x2, y2 = cache[self.other_origin]
        elif self.other_origin in visited:
            return None
        else:
            visited.append(self)
            x2, y2 = get_coordinates_from_pool(
                locations[self.other_origin], locations, cache, visited
            )
            cache[self.other_origin] = (x2, y2)
        return (x1 + x2) // 2, (y1 + y2) // 2

    def __repr__(self) -> str:
        return f"is between {self.origin} and {self.other_origin}"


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
                if target not in locations:
                    locations[target] = []
                locations[target].append(location)
                print(target, locations[target])
                break

    print()
    return locations
