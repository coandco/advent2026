import time
from itertools import combinations

from utils import BaseCoord, read_data


class Coord(BaseCoord):
    def __floordiv__(self, other: int) -> "Coord":
        return Coord(x=self.x // other, y=self.y // other)

    def __neg__(self):
        return Coord(x=-self.x, y=-self.y)

    @staticmethod
    def from_pair(pair: str) -> "Coord":
        x, y = pair.split(",")
        return Coord(x=int(x), y=int(y))


class Locations:
    locs: dict[str, Coord]

    def __init__(self, raw_locs: str):
        locs: dict[str, Coord] = {}
        offsets: dict[tuple[str, str], Coord] = {}
        midpoints: list[tuple[str, str, str]] = []
        for line in raw_locs.splitlines():
            match line.split():
                case a, _, _, c:  # "a is at 0,0"
                    locs[a] = Coord.from_pair(c)
                case a, _, c, _, b:  # "a is +1,-1 from b"
                    offsets[b, a] = Coord.from_pair(c)
                    offsets[a, b] = -Coord.from_pair(c)
                case m, _, _, a, _, b:  # "m is between a and b"
                    midpoints.append((m, a, b))

        # Now that we have all of the rules recorded, make additional inferences from pairs of midpoints
        for (m1, a1, b1), (m2, a2, b2) in combinations(midpoints, 2):
            # The order of endpoints doesn't matter, so if we already have a midpoint statement from a to b
            # and we see b to a, the midpoints of the two are identical
            if (a1, b1) in ((a2, b2), (b2, a2)):
                offsets[m1, m2] = offsets[m2, m1] = Coord(x=0, y=0)

            # If two midpoints are the same point and one of the ends match, the other ends are the same as well
            if m1 == m2:
                if a1 == a2:
                    offsets[b1, b2] = offsets[b2, b1] = Coord(x=0, y=0)
                if a1 == b2:
                    offsets[b1, a2] = offsets[a2, b1] = Coord(x=0, y=0)
                if b1 == a2:
                    offsets[a1, b2] = offsets[b2, a1] = Coord(x=0, y=0)
                if b1 == b2:
                    offsets[a1, a2] = offsets[a2, a1] = Coord(x=0, y=0)

            # If the offsets of both ends are known and equal, the midpoints must therefore have the same offset
            if all(x in offsets for x in ((a1, a2), (b1, b2))) and offsets[a1, a2] == offsets[b1, b2]:
                offsets[m1, m2] = offsets[a1, a2]
                offsets[m2, m1] = -offsets[a1, a2]
            # And because endpoints are interchangeable, we have to test with swapped ends as well
            if all(x in offsets for x in ((a1, b2), (b1, a2))) and offsets[a1, b2] == offsets[b1, a2]:
                offsets[m1, m2] = offsets[a1, b2]
                offsets[m2, m1] = -offsets[a1, b2]

        # Now we should have all the information we need, so resolve points until we can't any more
        while True:
            old_num_known_points = len(locs)
            # Calculate any points that we have enough information for in the offsets
            for a, b in offsets:
                if a in locs:
                    locs[b] = locs[a] + offsets[a, b]

            # Calculate any points we have enough information for in the midpoints
            for m, a, b in midpoints:
                if all(x in locs for x in (a, b)):
                    locs[m] = (locs[a] + locs[b]) // 2
                if all(x in locs for x in (m, a)):
                    locs[b] = (locs[m] * 2) - locs[a]
                if all(x in locs for x in (m, b)):
                    locs[a] = (locs[m] * 2) - locs[b]
            # If we're not making any progress, we're done
            if len(locs) == old_num_known_points:
                break
        self.locs = locs


def main():
    locs = Locations(read_data())
    print(f"Part one: {locs.locs['SHOVEL'].x},{locs.locs['SHOVEL'].y}")
    print(f"Part two: {locs.locs['X'].x},{locs.locs['X'].y}")


if __name__ == "__main__":
    timer_start = time.monotonic()
    main()
    print(f"Time: {time.monotonic()-timer_start}")
