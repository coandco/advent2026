import re
import time
from functools import partial
from math import floor
from sys import maxsize
from typing import Callable, Iterable

from utils import read_data

DIGITS = re.compile(r"\d+")


class Machine:
    button_types: dict[str, Callable[..., int]] = {
        "oct": lambda _, val: int(f"{val:o}"),
        "bksp": lambda _, val: int(str(val)[:-1] or "0"),
        "*": lambda digits, val: val * digits[0],
        "/": lambda digits, val: floor(val / digits[0]),
        "->": lambda digits, val: int(str(val).replace(str(digits[0]), str(digits[1]))),
        "": lambda digits, val: int(str(val) + str(digits[0])) if val else digits[0],
    }

    def __init__(self, buttons_str: str):
        button_partials: dict[str, Callable[..., int]] = {}
        for button_str in buttons_str.split(" "):
            digits = [int(x) for x in DIGITS.findall(button_str)]
            for marker, func in self.button_types.items():
                if marker in button_str:
                    button_partials[button_str] = partial(func, digits)
                    break

        self.button_partials = button_partials

    def reachable_numbers(self, max_presses: int = 3) -> Iterable[int]:
        reached_nums = {0}
        for i in range(1, max_presses + 1):
            new_reached_nums = set(reached_nums)
            for num in reached_nums:
                for button in self.button_partials.values():
                    new_num = button(num)
                    if len(str(new_num)) <= 4:
                        new_reached_nums.add(new_num)
            if reached_nums == new_reached_nums:
                break
            reached_nums = new_reached_nums
        return reached_nums


def main():
    machine = Machine(read_data())
    print(f"Part one: {sum(machine.reachable_numbers(3))}")
    print(f"Part two: {sum(machine.reachable_numbers(maxsize))}")


if __name__ == "__main__":
    timer_start = time.monotonic()
    main()
    print(f"Time: {time.monotonic()-timer_start}")
