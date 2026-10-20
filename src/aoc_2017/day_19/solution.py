"""
Advent of Code 2017
Day 19: A Series of Tubes
"""

from aoc_utils import Grid


def _get_start_node(grid: Grid) -> tuple[int, int]:
    cols_with_val = [(i, j) for (i, j) in grid.where("|") if i == 0]
    if len(cols_with_val) != 1:
        raise ValueError("Could not find start node")
    return cols_with_val[0]


def parse_input(puzzle_input: list[str]) -> Grid:
    grid = Grid.from_puzzle_input(puzzle_input)
    return grid


def _solve(puzzle_input: list[str]) -> list[str]:
    grid = parse_input(puzzle_input)
    start_node = _get_start_node(grid)

    neighbors = list(grid.neighbors(start_node, exclude_vals={" "}))
    if len(neighbors) != 1:
        raise ValueError(f"Could not determine the next node after {start_node=}")
    next_node = neighbors[0]
    curr_node = start_node

    steps: list[str] = [str(grid.at(*curr_node))]
    while True:
        curr_dir = (next_node[0] - curr_node[0], next_node[1] - curr_node[1])
        prev_node = curr_node
        curr_node = next_node
        steps.append(str(grid.at(*curr_node)))
        neighbors = list(n for n in grid.neighbors(curr_node, exclude_vals={" "}) if n != prev_node)
        if len(neighbors) == 0:
            break

        # continue moving in the same direction
        next_node = (curr_node[0] + curr_dir[0], curr_node[1] + curr_dir[1])
        if next_node not in neighbors:
            assert len(neighbors) == 1
            next_node = neighbors[0]

    return steps


def solve_part_1(puzzle_input: list[str]):
    steps = _solve(puzzle_input)
    return "".join(val for val in steps if val not in "|-+")


def solve_part_2(puzzle_input: list[str]):
    steps = _solve(puzzle_input)
    return len(steps)
