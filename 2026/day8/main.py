# https://adventofcode.com/2026/day/8

import sys
from dataclasses import dataclass

sys.setrecursionlimit(8000)

input = """\
Seed: pwbtjcvn
Password start: 1344
Password length: 16
"""

test_input = """\
Seed: abcde
Password start: 60
Password length: 8
"""


@dataclass
class Input:
    seed: str
    pw_start: int
    pw_len: int

    @staticmethod
    def parse(input: str) -> Input:
        lines = input.splitlines()

        seed = lines[0].split(":")[1].strip()
        pw_start = int(lines[1].split(":")[1].strip())
        pw_len = int(lines[2].split(":")[1].strip())

        return Input(seed, pw_start, pw_len)


def step(prev_step: str, *, until_step_len, N=1):

    if len(prev_step) >= until_step_len:
        return prev_step

    N_idx = N - 1
    new_letters = prev_step[N_idx : N_idx + N]

    # print(new_letters)

    next_step = prev_step + "".join(list(reversed(new_letters)))

    # print(next_step)

    return step(
        next_step,
        until_step_len=until_step_len,
        N=N + 1,
    )


def get_extended_pt2(seed, extended_len):

    N = 1

    prev_step = seed

    while len(prev_step) < extended_len:
        print(N)
        N_idx = N - 1

        new_letters = prev_step[N_idx : N_idx + N]
        next_step = prev_step + "".join(list(reversed(new_letters)))

        prev_step = next_step
        N += 1

    return prev_step


def run(input_str: str, pw_start_offset=0):
    input = Input.parse(input_str)
    seed = input.seed
    st, l = input.pw_start - 1 + pw_start_offset, input.pw_len
    if pw_start_offset == 0:
        extended = step(
            seed,
            until_step_len=st + l,
        )
    else:
        extended = get_extended_pt2(seed, st + l)

    pw = extended[st : st + l]

    return pw


# part 1
test = run(test_input)
assert test == "dceacbed"

res = run(input)
print(res)

# part 1
pw_start_offset = 100000000000000

test = run(test_input, pw_start_offset=pw_start_offset)
print(test)
assert test == "edebcaac"

# res = run(input, pw_start_offset=pw_start_offset)
# print(res)
