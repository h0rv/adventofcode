# https://adventofcode.com/2026/day/7

from dataclasses import dataclass, field
from pathlib import Path

with Path("./input.txt").open("r") as f:
    content = f.read()


@dataclass(frozen=True)
class Cord:
    x: int
    y: int

    @staticmethod
    def parse(s: str) -> Cord:
        cs = s.strip().split(",")
        if len(cs) != 2:
            raise ValueError(s)
        return Cord(x=int(cs[0]), y=(int(cs[1])))

    @classmethod
    def inverse(cls, cord) -> Cord:
        return Cord(-cord.x, -cord.y)

    @classmethod
    def midpoint(cls, a: Cord, b: Cord) -> Cord:
        return Cord((a.x + b.x) // 2, (a.y + b.y) // 2)


@dataclass(frozen=True)
class Location:
    name: str
    cord: Cord | None = None
    is_from: dict[str, Cord] = field(default_factory=dict, compare=False)
    between: tuple[str, str] | None = None
    reflected_from: list[tuple[str, str]] = field(default_factory=list, compare=False)

    @staticmethod
    def merge(a: Location, b: Location) -> Location:
        assert a.name == b.name
        return Location(
            name=a.name,
            cord=a.cord or b.cord,
            is_from=a.is_from | b.is_from,
            between=a.between or b.between,
            reflected_from=a.reflected_from + b.reflected_from,
        )


def parse_line(line):
    words = line.split(" ")

    match words:
        case [A, "is", "at", cord]:
            location = Location(name=A, cord=Cord.parse(cord))
        case [A, "is", cords, "from", B]:
            location = Location(name=A, is_from={B: Cord.parse(cords)})
        case [A, "is", "between", B, "and", C]:
            location = Location(name=A, between=(B, C))
        case _:
            raise AssertionError("Expected code to be unreachable")

    return location


def dfs(
    locations, location, path: set[Location] | None = None, *, depth=1
) -> Cord | None:
    if path and location in path:
        return None
    if location.cord:
        return location.cord

    next_path = (path or set()) | {location}
    next_depth = depth + 1

    print(" " * depth, location, [p.name for p in path or []])

    for clue_name, cord in location.is_from.items():
        if clue_name in locations:
            clue_loc = locations[clue_name]

            if clues_cord := dfs(locations, clue_loc, next_path, depth=next_depth):
                return Cord(
                    clues_cord.x + cord.x,
                    clues_cord.y + cord.y,
                )

    if location.between:
        a_name = location.between[0]
        b_name = location.between[1]
        if a_name in locations and b_name in locations:
            a_loc = locations[a_name]
            b_loc = locations[b_name]

            if (a_cord := dfs(locations, a_loc, next_path, depth=next_depth)) and (
                b_cord := dfs(locations, b_loc, next_path, depth=next_depth)
            ):
                return Cord.midpoint(a_cord, b_cord)

    for a_name, b_name in location.reflected_from:
        if a_name in locations and b_name in locations:
            a_loc = locations[a_name]
            b_loc = locations[b_name]

            if (a_cord := dfs(locations, a_loc, next_path, depth=next_depth)) and (
                b_cord := dfs(locations, b_loc, next_path, depth=next_depth)
            ):
                return Cord(
                    2 * a_cord.x - b_cord.x,
                    2 * a_cord.y - b_cord.y,
                )


def find(input, location_name="SHOVEL"):
    lines = input.splitlines()

    locations = {}

    def add_location(loc):
        existing = locations.get(loc.name)
        locations[loc.name] = loc if existing is None else Location.merge(loc, existing)

    for line in lines:
        loc = parse_line(line)
        add_location(loc)

        if loc.is_from:
            other_name, offset = next(iter(loc.is_from.items()))
            add_location(
                Location(name=other_name, is_from={loc.name: Cord.inverse(offset)})
            )

        if loc.between:
            a_name, b_name = loc.between
            add_location(Location(name=a_name, reflected_from=[(loc.name, b_name)]))
            add_location(Location(name=b_name, reflected_from=[(loc.name, a_name)]))

    # for loc in locations.values():
    #     print(loc)

    find_loc = locations[location_name]
    print(f"{find_loc=}")

    cord = dfs(
        locations,
        find_loc,
    )

    print(f"{cord=}")

    return cord


test = """\
A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B"""

assert find(test) == Cord(x=10185, y=13797)
assert find(content) == Cord(x=17946, y=15472)
find(content, "X")
