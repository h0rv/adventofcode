# https://adventofcode.com/2026/day/6

from collections import defaultdict
from pathlib import Path

with Path("./input.txt").open("r") as f:
    content = f.read()

CORDS = {
    1: (47, 30),
    2: (29, 59),
    3: (56, 35),
}


def parse(input):

    connections = defaultdict(set)

    for line in input.splitlines():
        from_light, to_lights = line.split("-")
        to_lights = to_lights.split(",")
        for to_light in to_lights:
            connections[from_light].add(to_light)
            connections[to_light].add(from_light)

    return connections


def print_grid(grid):
    if not grid:
        return

    width = max(len(str(cell)) for row in grid for cell in row)
    h_link = "--"
    v_link = "|".center(width)

    for r_idx, row in enumerate(grid):
        cells = [f"{str(cell):>{width}}" for cell in row]
        print(h_link.join(cells))

        if r_idx < len(grid) - 1:
            sep = f"{' ' * len(h_link)}".join([v_link] * len(row))
            print(sep)


def is_border(conn, id_to_num_conns):
    return id_to_num_conns[conn] < 4


def filL_border_elem(grid, connections, id_to_num_conns, placed, x, y, is_row=True):
    curr = grid[y][x]

    view = grid[y] if is_row else [row[y] for row in grid]

    # print(f"{curr=}, {connections[curr]=}")
    # print(f"  {view=}, {placed=}")

    next_conn = None
    for conn in connections[curr]:
        if conn in view:
            continue
        if conn in placed:
            continue
        if not is_border(conn, id_to_num_conns):
            continue

        next_conn = conn

    if next_conn is None:
        return

    if is_row:
        grid[y][x + 1] = next_conn
    else:
        grid[y + 1][x] = next_conn
    placed.add(next_conn)


def build_grid(connections):

    grid_len = int(len(connections) ** (1 / 2))

    grid = [["X"] * grid_len for _ in range(grid_len)]

    id_to_num_conns = {from_: len(to) for from_, to in connections.items()}

    border_conns = [k for k in connections if id_to_num_conns[k] < 4]
    corners = [k for k in border_conns if id_to_num_conns[k] == 2]
    inner_border = [k for k in border_conns if id_to_num_conns[k] == 3]
    inner = [k for k in border_conns if id_to_num_conns[k] == 4]

    # print({k: v for k, v in id_to_num_conns.items() if k in corners})
    # print({k: v for k, v in id_to_num_conns.items() if k in inner_border})

    # seed first corner
    seed = corners[0]
    grid[0][0] = seed

    placed = {seed}

    for x in range(grid_len - 1):
        filL_border_elem(
            grid,
            connections,
            id_to_num_conns,
            placed,
            x,
            0,
        )

    # fill left side
    for x in [0, -1]:
        for y in range(grid_len - 1):
            filL_border_elem(
                grid,
                connections,
                id_to_num_conns,
                placed,
                x,
                y,
                is_row=False,
            )

    for x in range(grid_len - 1):
        filL_border_elem(
            grid,
            connections,
            id_to_num_conns,
            placed,
            x,
            len(grid) - 1,
        )

    # fill inner
    for y in range(1, len(grid) - 1):
        for x in range(1, len(grid) - 1):
            above, before = grid[y - 1][x], grid[y][x - 1]
            print(y, x)
            print(above, before)
            print(connections[above], connections[before])
            el = connections[above] & connections[before] - placed
            print(el)
            assert len(el) == 1
            el = next(iter(el))
            print(el)
            grid[y][x] = el
            placed.add(el)

    return grid


def find_cord(grid, id):
    for y in range(len(grid) - 1):
        for x in range(len(grid) - 1):
            if grid[y][x] == str(id):
                return x, y


def run(input):
    grid = build_grid(parse(input))
    mid = len(grid) // 2

    print_grid(grid)

    for id, (x, y) in CORDS.items():
        print(id)
        print("  grid cords: ", find_cord(grid, id))
        print("  target:     ", x, y)
        print()

    print("2026: ", find_cord(grid, "2026"))
    # x+20, y+26
    # 26+20, 11+26
    # 46, 37

    return grid[mid][mid]


test = """\
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3"""

print(run(test))
print(run(content))
assert run(content) == "1360"
