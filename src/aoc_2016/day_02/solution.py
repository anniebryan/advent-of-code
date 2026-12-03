"""
Advent of Code 2016
Day 2: Bathroom Security
"""

from aoc_utils import Grid

KEYPAD_PART_1 = """
123
456
789
"""

KEYPAD_PART_2 = """
..1..
.234.
56789
.ABC.
..D..
"""


def _move(keypad: Grid, x: int, y: int, instructions: str) -> tuple[int, int]:
    new_x, new_y = x, y
    for i in instructions:
        if i == "U":
            new_x = x - 1
        elif i == "D":
            new_x = x + 1
        elif i == "L":
            new_y = y - 1
        elif i == "R":
            new_y = y + 1
    if keypad.in_bounds(new_x, new_y) and keypad.at(new_x, new_y) not in keypad.exclude_vals:
        return new_x, new_y
    return x, y


def _solve(puzzle_input: list[str], keypad_string: str) -> str:
    keypad = Grid.from_puzzle_input(keypad_string.strip().splitlines(), exclude_vals={"."})
    x, y = keypad.where("5")[0]
    digits = []
    for line in puzzle_input:
        for i in line:
            x, y = _move(keypad, x, y, i)
        digits.append(keypad.at(x, y))
    return "".join(digits)


def solve_part_1(puzzle_input: list[str]) -> str:
    return _solve(puzzle_input, KEYPAD_PART_1)


def solve_part_2(puzzle_input: list[str]) -> str:
    return _solve(puzzle_input, KEYPAD_PART_2)
