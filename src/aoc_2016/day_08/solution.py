"""
Advent of Code 2016
Day 8: Two-Factor Authentication
"""

import re

from aoc_utils import Grid


def parse_input(puzzle_input: list[str]) -> tuple[Grid, list[str]]:
    match = re.match(r"screen is (\d+)x(\d+)", puzzle_input[0])
    if match is None:
        raise ValueError(f"Invalid input: {puzzle_input[0]}")
    screen_width = int(match.group(1))
    screen_height = int(match.group(2))
    screen = Grid.from_puzzle_input(["."]).repeat(screen_height, screen_width)
    instructions = puzzle_input[1:]
    return screen, instructions


def _execute_instruction(screen: Grid, inst: str) -> None:
    if (match := re.match(r"rect (\d+)x(\d+)", inst)):
        w = int(match.group(1))
        h = int(match.group(2))
        for i in range(h):
            for j in range(w):
                screen.set(i, j, "#")
    elif (match := re.match(r"rotate column x=(\d+) by (\d+)", inst)):
        col = int(match.group(1))
        by = int(match.group(2))
        col_vals = screen.values_at_column(col)
        for (i, j), val in col_vals.items():
            new_i = (i + by) % screen.height
            screen.set(new_i, j, val)
    elif (match := re.match(r"rotate row y=(\d+) by (\d+)", inst)):
        row = int(match.group(1))
        by = int(match.group(2))
        row_vals = screen.values_at_row(row)
        for (i, j), val in row_vals.items():
            new_j = (j + by) % screen.width
            screen.set(i, new_j, val)
    else:
        raise ValueError(f"Invalid instruction: {inst}")


def _display_screen(screen: Grid) -> str:
    for loc in screen.where("."):
        screen.set(loc[0], loc[1], " ")
    return screen.__repr__(default_value=" ", current_pos=None)


def solve_part_1(puzzle_input: list[str]) -> int:
    screen, instructions = parse_input(puzzle_input)
    for inst in instructions:
        _execute_instruction(screen, inst)
    return len(screen.where("#"))


def solve_part_2(puzzle_input: list[str]) -> str:
    screen, instructions = parse_input(puzzle_input)
    for inst in instructions:
        _execute_instruction(screen, inst)
    return _display_screen(screen)
