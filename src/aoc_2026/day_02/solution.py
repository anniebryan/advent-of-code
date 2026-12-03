"""
Advent of Code 2026
Day 2: Fulminating Farmland
"""

COLORS = "roygbv"


def _move(curr_color: str, next_color: str) -> int:
    if curr_color == next_color:
        return 6
    curr_ix = COLORS.index(curr_color)
    next_ix = COLORS.index(next_color)
    return (next_ix - curr_ix) % 6


def _farthest_color(curr_color: str, instructions: list[str]) -> str:
    color_to_dist: dict[str, int] = {}
    for next_color in set(instructions):
        color_to_dist[next_color] = _move(curr_color, next_color)
    return max(color_to_dist.items(), key=lambda t: t[1])[0]


def solve_part_1(puzzle_input: list[str]) -> int:
    curr_color = "r"
    distance = 0
    for next_color in puzzle_input[0]:
        distance += _move(curr_color, next_color)
        curr_color = next_color
    return distance


def solve_part_2(puzzle_input: list[str]) -> int:
    curr_color = "r"
    distance = 0
    instructions = list(puzzle_input[0])
    while instructions:
        next_color = _farthest_color(curr_color, instructions)
        distance += _move(curr_color, next_color)
        instructions.pop(instructions.index(next_color))
        curr_color = next_color
    return distance
