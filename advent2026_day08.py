from utils import read_data
import time


def crypto(seed: str, pstart: int, plength: int) -> str:
    stepnum = 1
    while len(seed) <= pstart + plength:
        seed += seed[stepnum-1:2*stepnum-1][::-1]
        stepnum += 1
    return seed[pstart-1:pstart+plength-1]

TEST = """Seed: abcde
Password start: 60
Password length: 8"""

def main():
    raw_data = read_data().splitlines()
    seed = raw_data[0].split(": ")[1]
    pstart = int(raw_data[1].split(": ")[1])
    plength = int(raw_data[2].split(": ")[1])
    print(f"Part one: {crypto(seed, pstart, plength)}")



if __name__ == "__main__":
    timer_start = time.monotonic()
    main()
    print(f"Time: {time.monotonic()-timer_start}")
