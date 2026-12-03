# https://adventofcode.com/2026/day/3

from pathlib import Path

with Path("./input.txt").open("r") as f:
    content = f.read()


def is_square(forest, row_idx, col_idx, *, sq_len, transform=0):

    f_width, f_height = len(forest[0]), len(forest)

    cords = (
        (row_idx, col_idx + transform),  # top left - fixed
        (row_idx + transform, col_idx + sq_len),  # top right
        (row_idx + sq_len - transform, col_idx),  # bot left
        (row_idx + sq_len, col_idx + sq_len - transform),  # bot right
    )

    # print(f"{cords=} ({transform=}")

    for r, c in cords:
        if (r >= f_height) or (c >= f_width) or (r < 0) or (c < 0):
            # print("out of bounds")
            return None
        if forest[r][c] != "#":
            return None

    # square!
    # print(f"square found at {cords=}")
    return sorted(cords)


def find_squares(
    *,
    forest,
    row_idx,
    col_idx,
):

    f_width, f_height = len(forest[0]), len(forest)

    squares = []
    for sq_len in range(1, f_width):
        for transform in range(1, f_width - col_idx):
            cords = is_square(
                forest, row_idx, col_idx, sq_len=sq_len, transform=transform
            )
            if not cords:
                continue

            if cords in squares:
                continue

            squares.append(cords)

    return squares


def get_squares(forest_str):
    forest = [list(s) for s in forest_str.split()]

    squares = []
    for row_idx, row in enumerate(forest):
        for col_idx, _ in enumerate(row):
            if square_cords := find_squares(
                forest=forest,
                col_idx=col_idx,
                row_idx=row_idx,
            ):
                for sq_cord in square_cords:
                    if sq_cord in squares:
                        continue

                    squares.append(sq_cord)
    # print(f"{squares=}")
    print(f"{len(squares)=}")
    return len(squares)


part1_tests = [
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
    (content, 343),
]

# for f, exp in part1_tests:
#     print(f)
#     assert get_squares(f) == exp


part2_tests = [
    (
        """\
.#...
....#
.....
#....
...#.""",
        1,
    ),
    (
        """\
#.###
.##.#
##.##
.#.#.
.##.#""",
        5,
    ),
    (
        """\
#######
#######
#######
#######
#######
#######
#######""",
        196,
    ),
]

for f, exp in part2_tests:
    print(f)
    assert get_squares(f) == exp

print(f"{get_squares(content)=}")
