import time
from collections import defaultdict
from typing import Iterable

from utils import BaseCoord, read_data


class Coord(BaseCoord):
    def all_n_away(self, n: int) -> Iterable["Coord"]:
        for dx in range(-n, n + 1):
            dy = n - abs(dx)
            # Output the upper side
            yield Coord(x=self.x + dx, y=self.y + dy)
            # Output the lower side if we're not on the meridian
            if dy != 0:
                yield Coord(x=self.x + dx, y=self.y - dy)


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

    def find_top_left(self) -> tuple[int, dict[int, int]]:
        for corner in self.corners():
            distances = self.distances(corner)
            # Point 1 (47,30) is in the +x/+y direction from the top-left corner,
            # and point 3 (56,35) in the +x/+y direction from point 1.  Therefore,
            # d(top-left, 3) - d(top-left, 1) should equal d(3, 1)
            p1_p3_distance = Coord(47, 30).distance(Coord(56, 35))
            if (distances[3] - distances[1]) == p1_p3_distance:
                return corner, distances
        raise Exception("Couldn't find top-left corner!")

    def get_coord_for(self, node: int) -> str:
        origin_distances = self.distances(node)
        top_left, tl_distances = self.find_top_left()
        o1, o2, o3 = origin_distances[1], origin_distances[2], origin_distances[3]
        p1, p2, p3 = Coord(x=47, y=30), Coord(x=29, y=59), Coord(x=56, y=35)
        # With each known coord and our distance from it, we get a set of possible coordinates that fit
        # that distance.  By taking the set intersection of them, we can narrow our search down to just a few points.
        possible_points = set(p1.all_n_away(o1)) & set(p2.all_n_away(o2)) & set(p3.all_n_away(o3))
        # We know that the top-left corner is up and to the left of p1, so we know that the sum of the corner's coordinates
        # must be equal to the sum of p1's coordinates minus the distance
        tl_x_plus_y = p1.x + p1.y - tl_distances[1]
        for point in possible_points:
            # Similarly, we know that for the real point, it's down and to the right of the top-left corner,
            # so the sum of its coordinates must be the sum of the corner's coordinates plus the distance to the corner
            if point.x + point.y == origin_distances[top_left] + tl_x_plus_y:
                return f"{point.x},{point.y}"
        raise Exception(f"Wasn't able to get the coords for node {node}!")


def main():
    lights = Connections(read_data())
    print(f"Part one: {lights.find_middle()}")
    print(f"Part two: {lights.get_coord_for(2026)}")


if __name__ == "__main__":
    timer_start = time.monotonic()
    main()
    print(f"Time: {time.monotonic()-timer_start}")
