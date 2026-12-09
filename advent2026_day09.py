from collections import defaultdict

from utils import read_data, BaseCoord as Coord
import time
from typing import NamedTuple

DIRECTIONS = {"N": Coord(x=0, y=-1), "E": Coord(x=1, y=0), "S": Coord(x=0, y=1), "W": Coord(x=-1, y=0)}
FLIP = {"N": "S", "S": "N", "W": "E", "E": "W"}
ALL_DIRS = frozenset({"N", "S", "E", "W"})

TRACES: dict[str, frozenset[str]] = {
    "|": frozenset({"N", "S"}),
    "-": frozenset({"E", "W"}),
    "F": frozenset({"S", "E"}),
    "7": frozenset({"S", "W"}),
    "L": frozenset({"N", "E"}),
    "J": frozenset({"N", "W"}),
    ".": frozenset()
}
REVERSED_TRACES: dict[frozenset[str], str] = {v: k for k, v in TRACES.items()}

class Tile(NamedTuple):
    ruled_out: frozenset[str]
    connections: frozenset[str]

    def rule_out(self, direction: str) -> 'Tile':
        return Tile(ruled_out=self.ruled_out | {direction}, connections=self.connections)

    def set_ruled_out(self, ruled_out: set[str] | frozenset[str]) -> 'Tile':
        return Tile(ruled_out=frozenset(ruled_out), connections=self.connections)

    def add_connection(self, direction: str) -> 'Tile':
        return Tile(ruled_out=self.ruled_out, connections=self.connections | {direction})

    def set_connections(self, connections: set[str] | frozenset[str]) -> 'Tile':
        return Tile(ruled_out=self.ruled_out, connections=frozenset(connections))

    @staticmethod
    def from_char(char: str = "#") -> 'Tile':
        ruled_out, connections = frozenset(), frozenset()
        match char:
            case "#":
                ruled_out = frozenset(ALL_DIRS)
            case ".":
                connections = ruled_out = frozenset() # No connections, no ruled-out connections
            case "|" | "-" | "F" | "7" | "L" | "J" as char:
                connections = frozenset(TRACES[char])
                ruled_out = ALL_DIRS - TRACES[char]
        return Tile(ruled_out=ruled_out, connections=connections)

    def __str__(self) -> str:
        match (len(self.ruled_out), len(self.connections)):
            case 2, 2:
                return REVERSED_TRACES[self.connections]
            case 4, 0:
                return "#"
            case _:
                return "."


class Mainboard:
    grid: dict[Coord, Tile]
    min_x: int
    max_x: int
    min_y: int
    max_y: int

    def __init__(self, raw_board: str):
        grid: dict[Coord, Tile] = defaultdict(lambda: Tile.from_char("#"))
        for y, line in enumerate(raw_board.splitlines()):
            for x, char in enumerate(line):
                grid[Coord(x=x, y=y)] = Tile.from_char(char)
        self.grid = grid
        self.min_x, self.min_y = min(x.x for x in grid), min(x.y for x in grid)
        self.max_x, self.max_y = max(x.x for x in grid), max(x.y for x in grid)

    def reconstruct(self):
        while True:
            new_grid = self.grid.copy()
            for y in range(self.min_y, self.max_y + 1):
                for x in range(self.min_x, self.max_x + 1):
                    coord = Coord(x=x, y=y)
                    for neighbor in ALL_DIRS:
                        if FLIP[neighbor] in new_grid[coord + DIRECTIONS[neighbor]].ruled_out:
                            new_grid[coord] = new_grid[coord].rule_out(neighbor)
                        if FLIP[neighbor] in new_grid[coord + DIRECTIONS[neighbor]].connections:
                            new_grid[coord] = new_grid[coord].add_connection(neighbor)
                    if len(new_grid[coord].ruled_out) == 2:
                        new_grid[coord] = new_grid[coord].set_connections(ALL_DIRS - new_grid[coord].ruled_out)
                    if len(new_grid[coord].connections) == 2:
                        new_grid[coord] = new_grid[coord].set_ruled_out(ALL_DIRS - new_grid[coord].connections)

            # If nothing changed this round, we're done
            if new_grid == self.grid:
                break
            self.grid = new_grid

    def score(self) -> int:
        score = 0
        score_map = {".": 0, "|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
        for y in range(self.min_y, self.max_y+1):
            for x in range(self.min_x, self.max_y+1):
                coord = Coord(x=x, y=y)
                tile = self.grid[coord]
                score += (1 + y + (x*1000)) * score_map[REVERSED_TRACES.get(tile.connections, ".")]
        return score

    def __str__(self) -> str:
        lines = []
        for y in range(self.min_y, self.max_y+1):
            line = []
            for x in range(self.min_x, self.max_x+1):
                line.append(str(self.grid[Coord(x=x, y=y)]))
            lines.append("".join(line))
        return "\n".join(lines)




TEST = """...#..
......
F...F.
L..7..
......
...#.."""


def main():
    mainboard = Mainboard(read_data())
    #print(mainboard)
    mainboard.reconstruct()
    #print(mainboard)
    print(f"Part one: {mainboard.score()}")


if __name__ == "__main__":
    timer_start = time.monotonic()
    main()
    print(f"Time: {time.monotonic()-timer_start}")
