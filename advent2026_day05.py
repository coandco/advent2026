import re
import time
from functools import partial
from math import floor
from sys import maxsize
from typing import Callable, Iterable

from utils import read_data


class Machine:
    buttons: dict[str, Callable[..., int]] = {}

    def __init__(self, buttons_str: str):
        buttons: dict[str, Callable[..., int]] = {}
        for button_str in buttons_str.split(" "):
            if m := re.fullmatch(r"\[(\d)]", button_str):
                buttons[button_str] = partial(Machine.append, int(m.group(1)))
            elif m := re.fullmatch(r"\[\*(\d+)]", button_str):
                buttons[button_str] = partial(Machine.mult, int(m.group(1)))
            elif m := re.fullmatch(r"\[/(\d+)]", button_str):
                buttons[button_str] = partial(Machine.div, int(m.group(1)))
            elif m := re.fullmatch(r"\[(\d+)->(\d+)]", button_str):
                buttons[button_str] = partial(Machine.replace, int(m.group(1)), int(m.group(2)))
            elif button_str == "[oct]":
                buttons[button_str] = Machine.oct
            elif button_str == "[bksp]":
                buttons[button_str] = Machine.bksp
        self.buttons = buttons

    def reachable_numbers(self, max_presses: int = 3) -> Iterable[int]:
        reached_nums = {0}
        for i in range(1, max_presses + 1):
            new_reached_nums = set(reached_nums)
            for num in reached_nums:
                for button in self.buttons:
                    new_num = self.buttons[button](num)
                    if len(str(new_num)) <= 4:
                        new_reached_nums.add(new_num)
            if reached_nums == new_reached_nums:
                break
            reached_nums = new_reached_nums
        return reached_nums

    @staticmethod
    def append(num: int, val: int) -> int:
        if val == 0:
            return num
        return int(str(val) + str(num))

    @staticmethod
    def mult(num: int, val: int) -> int:
        return val * num

    @staticmethod
    def div(num: int, val: int) -> int:
        return floor(val / num)

    @staticmethod
    def replace(num_from: int, num_to: int, val: int) -> int:
        return int(str(val).replace(str(num_from), str(num_to)))

    @staticmethod
    def oct(val: int) -> int:
        return int(f"{val:o}")

    @staticmethod
    def bksp(val: int) -> int:
        return int(str(val)[:-1] or "0")


def main():
    machine = Machine(read_data())
    print(f"Part one: {sum(machine.reachable_numbers(3))}")
    print(f"Part two: {sum(machine.reachable_numbers(maxsize))}")


if __name__ == "__main__":
    timer_start = time.monotonic()
    main()
    print(f"Time: {time.monotonic()-timer_start}")
