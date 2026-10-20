"""
Advent of Code 2021
Day 7: The Threachery of Whales
"""

from typing import Callable


def parse_input(puzzle_input: list[str]) -> list[int]:
    return [int(val) for val in puzzle_input[0].split(",")]


def _min_distance(positions: list[int], distance_fn: Callable) -> int:
    return min([distance_fn(i, positions) for i in range(max(positions))])


def _abs_distance(i: int, positions: list[int]) -> int:
    return int(sum(abs(p - i) for p in positions))


def _distance(i: int, positions: list[int]) -> int:
    return int(sum(abs(p - i) * (abs(p - i) + 1) / 2 for p in positions))


def solve_part_1(puzzle_input: list[str]) -> int:
    positions = parse_input(puzzle_input)
    return _min_distance(positions, _abs_distance)


def solve_part_2(puzzle_input: list[str]) -> int:
    positions = parse_input(puzzle_input)
    return _min_distance(positions, _distance)
