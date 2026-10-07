"""
Advent of Code 2020
Day 3: Toboggan Trajectory
"""

from math import prod


def parse_input(puzzle_input: list[str]) -> list[str]:
    return puzzle_input


def _num_trees(grid, right, down):
    width = len([i for i in grid[0] if i == "." or i == "#"])
    num_trees = 0
    y = 0
    for x in range(len(grid)):
        if x % down == 0:
            if grid[x][y] == "#":  # tree
                num_trees += 1
            y += right
            y %= width
    return num_trees


def solve_part_1(puzzle_input: list[str]):
    grid = parse_input(puzzle_input)
    return _num_trees(grid, 3, 1)


def solve_part_2(puzzle_input: list[str]):
    grid = parse_input(puzzle_input)
    all_ways = [(1, 1), (3, 1), (5, 1), (7, 1), (1, 2)]
    return prod([_num_trees(grid, *way) for way in all_ways])
