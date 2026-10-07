"""
Advent of Code 2019
Day 1: The Tyranny of the Rocket Equation
"""


def parse_input(puzzle_input: list[str]) -> list[int]:
    masses = [int(m) for m in puzzle_input]
    return masses


def _get_fuel(mass: int) -> int:
    """
    :return:
    >>> get_fuel(1969)
    654
    >>> get_fuel(100756)
    33583
    """
    return int(mass / 3) - 2


def _get_total_fuel(mass: int) -> int:
    """
    :return:
    >>> get_total_fuel(1969)
    966
    >>> get_total_fuel(100756)
    50346
    """
    initial_fuel = int(mass / 3) - 2
    if initial_fuel <= 0:
        return 0
    return initial_fuel + _get_total_fuel(initial_fuel)


def solve_part_1(puzzle_input: list[str]):
    masses = parse_input(puzzle_input)
    return sum([_get_fuel(m) for m in masses])


def solve_part_2(puzzle_input: list[str]):
    masses = parse_input(puzzle_input)
    return sum([_get_total_fuel(m) for m in masses])
