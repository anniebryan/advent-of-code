"""
Advent of Code 2022
Day 6: Tuning Trouble
"""


def parse_input(puzzle_input: list[str]) -> str:
    return puzzle_input[0]


def _all_different(last_elems):
    return len(last_elems) == len(set(last_elems))


def _find_marker(p, n):
    last_n = tuple(p[:n])
    for i, ch in enumerate(p[n:]):
        if _all_different(last_n):
            return i + n
        else:
            last_n = last_n[1:] + (ch,)


def solve_part_1(puzzle_input: list[str]):
    p = parse_input(puzzle_input)
    return _find_marker(p, 4)


def solve_part_2(puzzle_input: list[str]):
    p = parse_input(puzzle_input)
    return _find_marker(p, 14)
