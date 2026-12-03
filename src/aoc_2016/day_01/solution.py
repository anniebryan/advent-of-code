"""
Advent of Code 2016
Day 1: No Time for a Taxicab
"""


def parse_input(puzzle_input: list[str]) -> list[tuple[str, int]]:
    directions = puzzle_input[0].split(", ")
    return [(d[0], int(d[1:])) for d in directions]


def _turn(direction: str, dx: int, dy: int) -> tuple[int, int]:
    if direction == "R":
        return dy, -dx
    if direction == "L":
        return -dy, dx
    raise ValueError(f"Invalid direction: {direction}")


def solve_part_1(puzzle_input: list[str]) -> int:
    directions = parse_input(puzzle_input)
    x, y = 0, 0
    dx, dy = 0, 1  # facing north
    for d, num in directions:
        dx, dy = _turn(d, dx, dy)
        x += dx * num
        y += dy * num
    return abs(x) + abs(y)


def solve_part_2(puzzle_input: list[str]) -> int:
    directions = parse_input(puzzle_input)
    x, y = 0, 0
    dx, dy = 0, 1  # facing north
    visited = set()
    visited.add((x, y))
    for d, num in directions:
        dx, dy = _turn(d, dx, dy)
        for _ in range(num):
            x += dx
            y += dy
            if (x, y) in visited:
                return abs(x) + abs(y)
            visited.add((x, y))
    raise ValueError("No location visited twice")
