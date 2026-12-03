# https://adventofcode.com/2026/day/3

from pathlib import Path

with Path("./input.txt").open("r") as f:
    content = f.read()


def find_squares(
    *,
    forest,
    row_idx,
    col_idx,
):

    f_width, f_height = len(forest[0]), len(forest)

    def is_square(row_idx, col_idx, next_col_idx):

        dist = next_col_idx - col_idx
        right = col_idx + dist
        down = row_idx + dist

        cords = (
            (row_idx, col_idx),  # top left - fixed
            (row_idx, right),  # top right
            (down, col_idx),  # bot left
            (down, right),  # bot right
        )

        # print(dist)

        for r, c in cords:
            if (r >= f_height) or (c >= f_width):
                # print("out of bounds")
                return
            if forest[r][c] != "#":
                return

        # square!
        print(f"square found at {cords=}")
        return True

    return len(
        list(
            filter(
                None,
                [
                    is_square(row_idx, col_idx, col_idx + i)
                    for i in range(1, f_width - col_idx)
                ],
            )
        )
    )


def get_squares(forest_str):
    forest = [list(s) for s in forest_str.split()]

    squares = 0
    for row_idx, row in enumerate(forest):
        for col_idx, _ in enumerate(row):
            if squares_found := find_squares(
                forest=forest,
                col_idx=col_idx,
                row_idx=row_idx,
            ):
                squares += squares_found
    print(f"{squares=}")
    return squares


tests = [
    (
        """\
#..#
.##.
.##.
#..#""",
        2,
    ),
    (
        """\
#...#..
.......
..#...#
.......
#...#..
.......
..#...#""",
        2,
    ),
    (
        """\
#...#
.....
..#.#
.....
#.#.#""",
        2,
    ),
    (
        """\
.##..
.##.#
.....
#.##.
..##.""",
        2,
    ),
    (
        """\
#.#.#
.....
#.#.#
.....
#.#.#""",
        5,
    ),
    (
        """\
#####
#####
#####
#####
#####""",
        30,
    ),
]

for f, exp in tests:
    print(f)
    assert get_squares(f) == exp


print(f"{get_squares(content)=}")
