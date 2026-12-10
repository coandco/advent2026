import time
from math import prod

from utils import BaseCoord as Coord
from utils import read_data


class Region:
    grid: set[Coord]
    robots: list[Coord]
    shelters: list[Coord]
    min_x: int
    min_y: int
    max_x: int
    max_y: int

    def __init__(self, raw_region: str):
        grid: set[Coord] = set()
        robots: list[Coord] = []
        shelters: list[Coord] = []
        for y, line in enumerate(raw_region.splitlines()):
            for x, char in enumerate(line):
                coord = Coord(x=x, y=y)
                match char:
                    case ".":
                        grid.add(coord)
                    case "@":
                        grid.add(coord)
                        robots.append(coord)
                    case "S":
                        grid.add(coord)
                        shelters.append(coord)
                    case _:
                        pass
        self.min_x, self.min_y = min(x.x for x in grid), min(x.y for x in grid)
        self.max_x, self.max_y = max(x.x for x in grid), max(x.y for x in grid)
        self.grid = grid
        self.robots = robots
        self.shelters = shelters

    def flood(self, source: Coord) -> dict[Coord, int]:
        distances: dict[Coord, int] = {source: 0}
        steps = 0
        frontier = {source}
        while frontier:
            steps += 1
            new_frontier = set()
            for coord in frontier:
                new_frontier |= {x for x in coord.cardinal_neighbors() if x in self.grid and x not in distances}
            distances |= {x: steps for x in new_frontier}
            frontier = new_frontier
        return distances

    def total_steps_p1(self) -> int:
        total = 0
        for shelter in self.shelters:
            shelter_distances = self.flood(shelter)
            total += sum(shelter_distances.get(x, 0) for x in self.robots)
        return total


def main():
    regions = [Region(x) for x in read_data().split("\n\n")]
    print(f"Part one: {prod(x.total_steps_p1() for x in regions)}")


if __name__ == "__main__":
    timer_start = time.monotonic()
    main()
    print(f"Time: {time.monotonic()-timer_start}")
