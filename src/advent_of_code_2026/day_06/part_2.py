import copy
from collections import deque


def find_light_coordinates(
    filename: str,
    coords_1: tuple[int, int],
    coords_2: tuple[int, int],
    coords_3: tuple[int, int],
    id: str,
) -> tuple[int, int]:
    with open(filename, "r") as file:
        lines: list[str] = file.readlines()
        connections: dict[str, set[str]] = {}
        for line in lines:
            origin, rest = line.strip().split("-", maxsplit=1)
            destinations = rest.split(",")
            connections[origin] = set(destinations)

    all_connections = copy.deepcopy(connections)
    for origin, destinations in connections.items():
        for destination in destinations:
            if destination not in all_connections:
                all_connections[destination] = set()
            all_connections[destination].add(origin)

    absolute_coordinates = {"1": coords_1, "2": coords_2, "3": coords_3}

    corners = [key for key, values in all_connections.items() if len(values) == 2]
    side_length = int(len(all_connections) ** (1 / 2))

    def distances_from(start: str) -> dict[str, int]:
        distances: dict[str, int] = {start: 0}
        queue: deque[str] = deque([start])

        while queue:
            current = queue.popleft()
            for neighbor in all_connections[current]:
                if neighbor not in distances:
                    distances[neighbor] = distances[current] + 1
                    queue.append(neighbor)

        return distances

    corner_A = corners[0]
    distances_from_A = distances_from(corner_A)
    corner_B = next(
        corner for corner in corners if distances_from_A[corner] == side_length - 1
    )
    distances_from_B = distances_from(corner_B)

    def get_relative_coordinates(node: str) -> tuple[int, int]:
        x = ((side_length - 1) + distances_from_A[node] - distances_from_B[node]) // 2
        y = distances_from_A[node] - x
        return x, y

    relative_coordinates = {
        corner_A: (0, 0),
        corner_B: (side_length - 1, 0),
        id: get_relative_coordinates(id),
        "1": get_relative_coordinates("1"),
        "2": get_relative_coordinates("2"),
        "3": get_relative_coordinates("3"),
    }

    for operation in [
        lambda x, y: (x, y),
        lambda x, y: (-y, x),
        lambda x, y: (-x, -y),
        lambda x, y: (y, -x),
        lambda x, y: (x, -y),
        lambda x, y: (-x, y),
        lambda x, y: (y, x),
        lambda x, y: (-y, -x),
    ]:
        candidate_1 = operation(*relative_coordinates["1"])
        shift = (
            absolute_coordinates["1"][0] - candidate_1[0],
            absolute_coordinates["1"][1] - candidate_1[1],
        )

        candidate_2 = operation(*relative_coordinates["2"])
        shifted_2 = (candidate_2[0] + shift[0], candidate_2[1] + shift[1])
        if shifted_2 != absolute_coordinates["2"]:
            continue

        candidate_3 = operation(*relative_coordinates["3"])
        shifted_3 = (candidate_3[0] + shift[0], candidate_3[1] + shift[1])
        if shifted_3 != absolute_coordinates["3"]:
            continue

        candidate_id = operation(*relative_coordinates[id])
        return candidate_id[0] + shift[0], candidate_id[1] + shift[1]

    raise RuntimeError("no valid operation found")


if __name__ == "__main__":
    result: tuple[int, int] = find_light_coordinates(
        "inputs/day_06/input.txt", (47, 30), (29, 59), (56, 35), "2026"
    )
    print(f"{result[0]},{result[1]}")
