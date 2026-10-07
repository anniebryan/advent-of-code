"""
Advent of Code 2022
Day 14: Regolith Reservoir
"""


def _points(line):
    path = []
    for point in line.split(" -> "):
        x, y = point.split(",")
        path.append((int(x), int(y)))

    start_point = path[0]
    for point in path[1:]:
        x, y = start_point
        if x == point[0]:
            for j in range(min(y, point[1]), max(y, point[1]) + 1):
                yield (x, j)
        if y == point[1]:
            for i in range(min(x, point[0]), max(x, point[0]) + 1):
                yield (i, y)
        start_point = point


def parse_input(puzzle_input: list[str]) -> tuple[set[tuple[int, int]], int]:
    rock = set()
    for line in puzzle_input:
        for point in _points(line):
            rock.add(point)
    ys = {p[1] for p in rock}
    return rock, max(ys)


def _move(sand_loc, rock, sand):
    x, y = sand_loc
    filled = rock.union(sand)

    down = (x, y + 1)
    if down not in filled:
        return down

    diag_left = (x - 1, y + 1)
    if diag_left not in filled:
        return diag_left

    diag_right = (x + 1, y + 1)
    if diag_right not in filled:
        return diag_right

    # can't move
    return sand_loc


def _print_pile(rock, sand):
    filled = rock.union(sand)
    xs = {p[0] for p in filled}
    ys = {p[1] for p in filled}
    s = []
    for y in range(min(ys), max(ys) + 1):
        for x in range(min(xs), max(xs) + 1):
            if (x, y) in rock:
                s.append("#")
            elif (x, y) in sand:
                s.append("o")
            else:
                s.append(".")
        s.append("\n")
    print("".join(s))
    return


def _pour_sand(rock, y_max, sand_start, verbose=False):
    num_sand_dropped = 0
    sand = set()
    done = False
    while not done:
        if num_sand_dropped % 1000 == 0 and verbose:
            _print_pile(rock, sand)

        # drop sand
        (prev_sand_loc, sand_loc) = (sand_start, _move(sand_start, rock, sand))
        while prev_sand_loc != sand_loc and sand_loc[1] <= y_max:
            (prev_sand_loc, sand_loc) = (sand_loc, _move(sand_loc, rock, sand))

        if sand_loc[1] > y_max:
            done = True
        else:
            num_sand_dropped += 1
        if sand_loc == sand_start:
            done = True

        sand.add(sand_loc)
    return num_sand_dropped


def solve_part_1(puzzle_input: list[str]):
    rock, y_max = parse_input(puzzle_input)
    return _pour_sand(rock, y_max, (500, 0))


# TODO speedup
def solve_part_2(puzzle_input: list[str]):
    rock, y_max = parse_input(puzzle_input)

    floor_depth = y_max + 2
    floor = _points(f"{500 - floor_depth - 2},{floor_depth} -> {500 + floor_depth + 2},{floor_depth}")
    for point in floor:
        rock.add(point)
    return _pour_sand(rock, floor_depth, (500, 0))
