"""
Advent of Code 2017
Day 22: Sporifica Virus
"""

from aoc_utils import Grid


def parse_input(puzzle_input: list[str]) -> Grid:
    return Grid.from_puzzle_input(puzzle_input)


def _timestep(
        grid: Grid,
        x: int,
        y: int,
        dx: int,
        dy: int,
        num_infections: int,
        part_2: bool,
) -> tuple[int, int, int, int, int]:
    val = grid.at(x, y, ".")

    if val == ".":
        dx, dy = -dy, dx  # turn left
        if part_2:
            grid.set(x, y, "W")
        else:
            grid.set(x, y, "#")
            num_infections += 1
    elif val == "W":
        grid.set(x, y, "#")
        num_infections += 1
    elif val == "#":
        dx, dy = dy, -dx  # turn right
        if part_2:
            grid.set(x, y, "F")
        else:
            grid.set(x, y, ".")
    elif val == "F":
        dx, dy = -dx, -dy  # reverse direction
        grid.set(x, y, ".")
    else:
        raise ValueError(f"Unexpected {val=}")

    x += dx
    y += dy

    return x, y, dx, dy, num_infections


def _solve(puzzle_input: list[str], part_2: bool) -> int:
    num_bursts = 10_000_000 if part_2 else 10_000

    grid = parse_input(puzzle_input)

    midpoint = int(grid.max_i) // 2  # pyright: ignore[reportArgumentType]
    x, y = midpoint, midpoint
    dx, dy = (-1, 0)  # facing up

    num_infections = 0
    for _ in range(num_bursts):
        x, y, dx, dy, num_infections = _timestep(grid, x, y, dx, dy, num_infections, part_2)

    return num_infections


def solve_part_1(puzzle_input: list[str]) -> int:
    return _solve(puzzle_input, False)


def solve_part_2(puzzle_input: list[str]) -> int:
    return _solve(puzzle_input, True)
