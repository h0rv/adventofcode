# https://adventofcode.com/2026/day/5

from itertools import product
from pathlib import Path
from typing import assert_never

with Path("./input.txt").open("r") as f:
    content = f.read()

PART_1_MAX_PRESSES = 3
SCREEN_MAX = 9999


def _run(presses, display=0):
    for press in presses:
        # print(press, display)
        next_display = display
        match list(press):
            case [A]:
                next_display = display * 10 + int(A)
            case ["*", A]:
                next_display *= int(A)
            case ["/", A]:
                next_display //= int(A)
            case [A, "-", ">", B]:
                next_display = int(str(display).replace(A, B))
            case ["o", "c", "t"]:
                next_display = int(str(oct(display))[2:])
            case ["b", "k", "s", "p"]:
                next_display //= 10
            case _:
                assert_never(f"Unhandled op: {press}")

        if next_display > SCREEN_MAX:  # overflow - skip
            continue

        display = next_display

    return display


def run(buttons, max_presses=None):
    buttons = [press.strip("[]") for press in buttons.strip().split(" ")]

    max_presses = max_presses or len(buttons)

    press_perms = [
        p for k in range(1, max_presses + 1) for p in product(buttons, repeat=k)
    ]

    nums = set()
    for presses in press_perms:
        nums.add(_run(presses))
    return sum(nums)


def find_reachable(buttons):
    buttons = [press.strip("[]") for press in buttons.strip().split(" ")]

    seen = {0}
    pending = {0}

    while pending:
        p = pending.pop()

        for button in buttons:
            disp = _run([button], p)
            if disp not in seen:
                pending.add(disp)
            seen.add(disp)

    return sum(seen)


### part 1

display = run("[9] [*9] [/2] [1->9] [oct] [bksp]", PART_1_MAX_PRESSES)
print(f"{display=}")
assert display == 4268


display = run(content, PART_1_MAX_PRESSES)
print(f"{display=}")

### part 2

total = find_reachable("[9] [*9] [/2] [1->9] [oct] [bksp]")
print(f"{total=}")
assert total == 35_332_647

total = find_reachable(content)
print(f"{total=}")
