import time
from collections import defaultdict

from utils import read_data


class Connections:
    nodes: dict[int, set[int]]

    def __init__(self, raw_nodes: str):
        nodes = defaultdict(set)
        for line in raw_nodes.splitlines():
            left_raw, right_raw = line.split("-", maxsplit=1)
            left, right = int(left_raw), [int(x) for x in right_raw.split(",")]
            for conn in right:
                nodes[left].add(conn)
                nodes[conn].add(left)
        self.nodes = nodes

    def corners(self) -> list[int]:
        return [x for x in self.nodes if len(self.nodes[x]) == 2]

    def distances(self, start: int) -> dict[int, int]:
        distances = {start: 0}
        frontier = {start}
        while len(distances) < len(self.nodes):
            new_frontier = set()
            for node in frontier:
                for connection in self.nodes[node]:
                    if connection not in distances:
                        distances[connection] = distances[node] + 1
                        new_frontier.add(connection)
            frontier = new_frontier
        return distances

    def find_middle(self) -> int:
        corners = self.corners()
        for node in (x for x in self.nodes if len(self.nodes[x]) == 4):
            distances = self.distances(node)
            if all(distances[x] == distances[corners[0]] for x in corners):
                return node
        raise Exception("Couldn't find middle!")


def main():
    lights = Connections(read_data())
    print(f"Part one: {lights.find_middle()}")


if __name__ == "__main__":
    timer_start = time.monotonic()
    main()
    print(f"Time: {time.monotonic()-timer_start}")
