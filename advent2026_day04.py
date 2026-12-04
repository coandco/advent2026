import time
from collections import Counter
from itertools import islice

from utils import read_data


def chunks(iterable, size):
    it = iter(iterable)
    while chunk := list(islice(it, size)):
        yield chunk


def check_length(sequence: str, length: int) -> bool:
    known_colors = ["?"] * length

    def check_chunk(chunk) -> bool:
        for i, color in enumerate(chunk):
            if known_colors[i] == "?":
                known_colors[i] = color
                continue
            if color == "?":
                continue
            if known_colors[i] != color:
                return False
        return True

    for cur_chunk in chunks(sequence, length):
        if not check_chunk(cur_chunk):
            return False
    return True


def min_length(sequence: str) -> int:
    unique_letters = Counter(sequence)
    del unique_letters["?"]
    for length in range(max(1, len(unique_letters)), len(sequence) + 1):
        if check_length(sequence, length):
            return length
    raise Exception("This should never happen!  Couldn't find a min length")


def main():
    print(f"Part one: {sum(min_length(x) for x in read_data().splitlines())}")
    print(f"Part two: {min_length(read_data().replace('\n', ''))}")


if __name__ == "__main__":
    timer_start = time.monotonic()
    main()
    print(f"Time: {time.monotonic()-timer_start}")
