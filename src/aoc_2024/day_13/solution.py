"""
Advent of Code 2024
Day 13: Claw Contraption
"""

from dataclasses import dataclass
from typing import Generator

import regex as re

BUTTON_REGEX = re.compile(r"X\+(?P<x>\d+), Y\+(?P<y>\d+)")
PRIZE_REGEX = re.compile(r"X=(?P<x>\d+), Y=(?P<y>\d+)")

COST = {"A": 3, "B": 1}
MAX_PRESSES = 100
PRIZE_OFFSET = 10000000000000


@dataclass(frozen=True)
class Button:
    x: int
    y: int

    @classmethod
    def from_line(cls, line: str) -> "Button":
        match = re.match(BUTTON_REGEX, line.split(": ")[1])
        assert match is not None
        return Button(int(match.group("x")), int(match.group("y")))


@dataclass(frozen=True)
class Prize:
    x: int
    y: int

    @classmethod
    def from_line(cls, line: str) -> "Prize":
        match = re.match(PRIZE_REGEX, line.split(": ")[1])
        assert match is not None
        return Prize(int(match.group("x")), int(match.group("y")))


def parse_input(puzzle_input: list[str]) -> Generator[tuple[Button, Button, Prize]]:
    for i in range(0, len(puzzle_input), 4):
        button_a = Button.from_line(puzzle_input[i])
        button_b = Button.from_line(puzzle_input[i + 1])
        prize = Prize.from_line(puzzle_input[i + 2])
        yield (button_a, button_b, prize)


def _get_num_tokens(button_a: Button, button_b: Button, prize: Prize, part_2: bool) -> int:
    """If it is not possible to win, returns 0."""
    p_x = prize.x
    p_y = prize.y

    if part_2:
        p_x += PRIZE_OFFSET
        p_y += PRIZE_OFFSET

    # solve 2x2 system of equations
    matrix_det = button_a.x * button_b.y - button_a.y * button_b.x
    n_a = button_b.y * p_x - button_b.x * p_y
    n_b = button_a.x * p_y - button_a.y * p_x

    # only return if solution is an integer
    if n_a % matrix_det == 0 and n_b % matrix_det == 0:
        if part_2 or (int(n_a / matrix_det) <= MAX_PRESSES and int(n_b / matrix_det) <= MAX_PRESSES):
            return int(n_a / matrix_det) * COST["A"] + int(n_b / matrix_det) * COST["B"]

    return 0


def _solve(puzzle_input: list[str], part_2: bool) -> int:
    total_num_tokens = 0
    for (button_a, button_b, prize) in parse_input(puzzle_input):
        total_num_tokens += _get_num_tokens(button_a, button_b, prize, part_2)
    return total_num_tokens


def solve_part_1(puzzle_input: list[str]) -> int:
    return _solve(puzzle_input, False)


def solve_part_2(puzzle_input: list[str]) -> int:
    return _solve(puzzle_input, True)
