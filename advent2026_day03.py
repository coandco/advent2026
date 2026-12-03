from itertools import combinations

from utils import read_data, BaseCoord
import time

class Coord(BaseCoord):
    def swap(self) -> 'Coord':
        return Coord(x=self.y, y=self.x)

TEST = """#######
#######
#######
#######
#######
#######
#######"""

def read_trees(raw: str) -> set[Coord]:
    tree_cloud = set()
    for y, line in enumerate(raw.splitlines()):
        for x, char in enumerate(line):
            if char == "#":
                tree_cloud.add(Coord(x=x, y=y))
    return tree_cloud

def num_aligned_squares(tree_cloud: set[Coord]) -> int:
    num_squares = 0
    max_y = max(x.y for x in tree_cloud)
    rows: list[list[Coord]] = [[] for _ in range(max_y+1)]
    for tree in sorted(tree_cloud, key=lambda tree: (tree.y, tree.x)):
        rows[tree.y].append(tree)
    for row in rows:
        for i, top_left in enumerate(row):
            for top_right in row[i+1:]:
                side_length = top_right.x - top_left.x
                bottom_left = top_left + Coord(x=0, y=side_length)
                bottom_right = top_left + Coord(x=side_length, y=side_length)
                if all(x in tree_cloud for x in (bottom_left, bottom_right)):
                    num_squares += 1
    return num_squares

def num_rotated_squares(tree_cloud: set[Coord]) -> int:
    seen_squares: set[frozenset[Coord]] = set()
    for p1, p2 in combinations(tree_cloud, 2):
        side = p2 - p1
        p3 = p1 + Coord(x=-side.y, y=side.x)
        p4 = p3 + side
        if all (x in tree_cloud for x in (p3, p4)):
            seen_squares.add(frozenset((p1, p2, p3, p4)))
        p3 = p1 - Coord(x=-side.y, y=side.x)
        p4 = p3 + side
        if all(x in tree_cloud for x in (p3, p4)):
            seen_squares.add(frozenset((p1, p2, p3, p4)))
    return len(seen_squares)

def main():
    tree_cloud = read_trees(read_data())
    print(f"Part one: {num_aligned_squares(tree_cloud)}")
    print(f"Part two: {num_rotated_squares(tree_cloud)}")



if __name__ == "__main__":
    timer_start = time.monotonic()
    main()
    print(f"Time: {time.monotonic()-timer_start}")
