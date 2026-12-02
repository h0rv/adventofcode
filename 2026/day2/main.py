# https://adventofcode.com/2026/day/2

from pathlib import Path

with Path("./input.txt").open("r") as f:
    content = f.read()

waypoints = list("roygbv")
program = list(content.strip())

# print(waypoints)
# print(program)


def distance(from_, to):
    from_idx = waypoints.index(from_)
    to_idx = (waypoints + waypoints).index(to, from_idx + 1)

    dist = to_idx - from_idx

    # print(f"{from_=},  {to=}")
    # print(f"{from_idx=}, {to_idx=}")
    # print(f"{dist=}")

    return dist


def run(program):
    dist = 0
    cur = "r"
    for i in program:
        dist += distance(cur, i)
        cur = i

    # print(dist)

    return dist


print(run(program))

assert run(list("roygbv")) == 11
assert run(list("vbgyor")) == 30
assert run(list("vvvvvv")) == 35


def optimize(program):
    sorted_program = sorted(program, key=lambda i: waypoints.index(i))

    optimized = ""
    cur = "r"
    while sorted_program:
        next = max(sorted_program, key=lambda i: distance(cur, i))
        # print(next)
        optimized += next
        sorted_program.remove(next)

    # print(f"{program=} -> {optimized=}")

    return list(optimized)


test1 = list("vrvbvg")
assert optimize(test1) == list("rvvvbg")
assert run(optimize(test1)) == 33

test2 = list("groovyyoyo")
assert run(optimize(test2)) == 55

test3 = list("roygbvroygbvroygbv")
assert run(optimize(test3)) == 103

optimized_dist = run(optimize(program))
print(optimized_dist)
