"""
Advent of Code 2023
Day 11: Cosmic Expansion
"""

from aoc_utils import Point


def parse_input(puzzle_input: list[str], part_2: bool) -> set[Point]:
    NUM_TIMES_LARGER = 1000000 if part_2 else 2

    # map from puzzle index of non-empty row -> expanded row index
    row_map: dict[int, int] = {}
    empty_rows = 0
    for i in range(len(puzzle_input)):
        if set(puzzle_input[i]) == {"."}:
            empty_rows += 1
        else:
            row_map[i] = i + empty_rows * (NUM_TIMES_LARGER - 1)

    # map from puzzle index of non-empty col -> expanded col index
    col_map: dict[int, int] = {}
    empty_cols = 0
    for j in range(len(puzzle_input[0])):
        if set([row[j] for row in puzzle_input]) == {"."}:
            empty_cols += 1
        else:
            col_map[j] = j + empty_cols * (NUM_TIMES_LARGER - 1)

    # set of all (i, j) galaxy locations in the expanded space
    galaxy_locs: set[Point] = set()
    for i, row in enumerate(puzzle_input):
        for j, ch in enumerate(row):
            if ch == "#":
                galaxy_locs.add(Point(row_map[i], col_map[j]))
    return galaxy_locs


def _solve(galaxy_locs: set[Point]) -> int:
    all_dists: dict[tuple[Point, Point], int] = {}
    for loc_a in galaxy_locs:
        for loc_b in galaxy_locs:
            if loc_a < loc_b:
                all_dists[loc_a, loc_b] = loc_a.manhattan_dist(loc_b)
    return sum(all_dists.values())


def solve_part_1(puzzle_input: list[str]):
    galaxy_locs = parse_input(puzzle_input, False)
    return _solve(galaxy_locs)


def solve_part_2(puzzle_input: list[str]):
    galaxy_locs = parse_input(puzzle_input, True)
    return _solve(galaxy_locs)
