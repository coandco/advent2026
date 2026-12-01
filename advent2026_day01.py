import time
from collections import Counter
from math import prod

from utils import read_data


def main():
    INPUT = [int(x) for x in read_data().splitlines()]
    counts = Counter(INPUT)
    print(f"Part one: {prod(x[0] for x in counts.most_common()[:3])}")
    print(f"Part two: {prod(x[0] for x in counts.most_common()[-3:])}")


if __name__ == "__main__":
    timer_start = time.monotonic()
    main()
    print(f"Time: {time.monotonic()-timer_start}")
