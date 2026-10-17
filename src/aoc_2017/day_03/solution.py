"""
Advent of Code 2017
Day 3: Spiral Memory
"""

from aoc_utils import Grid


def parse_input(puzzle_input: list[str]):
    return int(puzzle_input[0])


def _solve(num: int, part_2: bool) -> int:
    g = Grid()

    curr_x, curr_y, curr_num = 0, 0, 1
    g.set(curr_x, curr_y, curr_num)

    dx, dy = 1, 0  # right
    prev_width, prev_height = g.width, g.height

    while curr_num < num:
        curr_x += dx
        curr_y += dy

        if part_2:
            neighbors = [int(g.at(*n)) for n in g.neighbors((curr_x, curr_y), include_diagonals=True)]
            curr_num = sum(neighbors)
        else:
            curr_num += 1

        g.set(curr_x, curr_y, curr_num)

        if g.width > prev_width or g.height > prev_height:
            dx, dy = -dy, dx  # turn left

        prev_width, prev_height = g.width, g.height

    if part_2:
        return curr_num
    else:
        return abs(curr_x) + abs(curr_y)


def solve_part_1(puzzle_input: list[str]) -> int:
    num = parse_input(puzzle_input)
    return _solve(num, False)


def solve_part_2(puzzle_input: list[str]) -> int:
    num = parse_input(puzzle_input)
    return _solve(num, True)
