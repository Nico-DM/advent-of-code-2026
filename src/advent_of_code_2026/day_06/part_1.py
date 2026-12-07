import copy
from collections import deque


def find_middle_light(filename: str) -> int:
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

    corners = [key for key, values in all_connections.items() if len(values) == 2]
    side_length = int(len(all_connections) ** (1 / 2))
    distance_to_center = side_length - 1

    def distances_from(start: str, max_distance: int) -> dict[str, int]:
        distances: dict[str, int] = {start: 0}
        queue: deque[str] = deque([start])

        while queue:
            current = queue.popleft()
            if distances[current] == max_distance:
                continue
            for neighbor in all_connections[current]:
                if neighbor not in distances:
                    distances[neighbor] = distances[current] + 1
                    queue.append(neighbor)

        return distances

    reachable_from_corner: list[set[str]] = []
    for corner in corners:
        distances = distances_from(corner, distance_to_center)
        reached = {
            node
            for node, distance in distances.items()
            if distance <= distance_to_center
        }
        reachable_from_corner.append(reached)

    reachable_from_all_corners = set.intersection(*reachable_from_corner)

    return int(reachable_from_all_corners.pop())


if __name__ == "__main__":
    result: int = find_middle_light("inputs/day_06/input.txt")
    print(f"{result}")
