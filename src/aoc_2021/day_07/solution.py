"""
Advent of Code 2021
Day 7: The Threachery of Whales
"""


def parse_input(puzzle_input):
    return [int(val) for val in puzzle_input[0].split(",")]


def _min_distance(positions, distance_fn):
    return min([distance_fn(i, positions) for i in range(max(positions))])


def solve_part_1(puzzle_input: list[str]):
    positions = parse_input(puzzle_input)
    abs_distance = lambda i, positions: int(sum([abs(p - i) for p in positions]))
    return _min_distance(positions, abs_distance)


def solve_part_2(puzzle_input: list[str]):
    positions = parse_input(puzzle_input)
    distance = lambda i, positions: int(sum([abs(p - i) * (abs(p - i) + 1) / 2 for p in positions]))
    return _min_distance(positions, distance)
