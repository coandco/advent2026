from collections import Counter

from utils import read_data
import time

DISTANCES: dict[str, dict[str, int]] = {
    "r": {"o": 1, "y": 2, "g": 3, "b": 4, "v": 5, "r": 6},
    "o": {"y": 1, "g": 2, "b": 3, "v": 4, "r": 5, "o": 6},
    "y": {"g": 1, "b": 2, "v": 3, "r": 4, "o": 5, "y": 6},
    "g": {"b": 1, "v": 2, "r": 3, "o": 4, "y": 5, "g": 6},
    "b": {"v": 1, "r": 2, "o": 3, "y": 4, "g": 5, "b": 6},
    "v": {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6},
}


def main():
    cur_char = "r"
    distance = 0
    for next_char in read_data():
        distance += DISTANCES[cur_char][next_char]
        cur_char = next_char
    print(f"Part one: {distance}")
    char_counts = Counter(read_data())
    new_data = "".join(x * char_counts[x] for x in "rvbgyo")
    cur_char = "r"
    distance = 0
    for next_char in new_data:
        distance += DISTANCES[cur_char][next_char]
        cur_char = next_char
    print(f"Part two: {distance}")



if __name__ == "__main__":
    timer_start = time.monotonic()
    main()
    print(f"Time: {time.monotonic()-timer_start}")
