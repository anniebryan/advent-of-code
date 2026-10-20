"""
Advent of Code 2021
Day 2: Dive!
"""

def _forward(x: tuple[str, int]) -> bool:
    return x[0] == "forward"


def _up(x: tuple[str, int]) -> bool:
    return x[0] == "up"


def _down(x: tuple[str, int]) -> bool:
    return x[0] == "down"


def _amount(x: tuple[str, int]) -> int:
    return x[1]


def parse_input(puzzle_input: list[str]) -> list[tuple[str, int]]:
    return [(n.split(" ")[0], int(n.split(" ")[1])) for n in puzzle_input]


def solve_part_1(puzzle_input: list[str]) -> int:
    commands = parse_input(puzzle_input)
    horiz = sum(map(_amount, filter(_forward, commands)))
    depth = sum(map(_amount, filter(_down, commands))) - sum(map(_amount, filter(_up, commands)))
    return horiz * depth


def solve_part_2(puzzle_input: list[str]) -> int:
    commands = parse_input(puzzle_input)
    horiz = sum(map(_amount, filter(_forward, commands)))
    depth, aim = 0, 0
    for x in commands:
        if _forward(x):
            depth += aim * _amount(x)
        elif _down(x):
            aim += _amount(x)
        elif _up(x):
            aim -= _amount(x)
    return horiz * depth
