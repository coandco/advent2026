import time
from collections import Counter

from utils import read_data

POSITIONS: dict[str, int] = {c: i for i, c in enumerate("roygbv")}


def calc_distance(start: str, end: str) -> int:
    if POSITIONS[end] > POSITIONS[start]:
        return POSITIONS[end] - POSITIONS[start]
    return 6 - POSITIONS[start] + POSITIONS[end]


def total_distance(waypoints: str) -> int:
    cur_char = "r"
    distance = 0
    for next_char in waypoints:
        distance += calc_distance(cur_char, next_char)
        cur_char = next_char
    return distance


def main():
    print(f"Part one: {total_distance(read_data())}")
    char_counts = Counter(read_data())
    new_data = "".join(x * char_counts[x] for x in "rvbgyo")
    print(f"Part two: {total_distance(new_data)}")


if __name__ == "__main__":
    timer_start = time.monotonic()
    main()
    print(f"Time: {time.monotonic()-timer_start}")
