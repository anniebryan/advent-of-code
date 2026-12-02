"""
Advent of Code 2016
Day 9: Explosives in Cyberspace
"""

import re
from collections import deque


def parse_input(puzzle_input: list[str]) -> str:
    return puzzle_input[0]


def _decompress(s: str) -> str:
    if "(" not in s:
        return s
    open_paren_ix = s.index("(")
    close_paren_ix = s.index(")", open_paren_ix)
    match = re.match(r"(\d+)x(\d+)", s[open_paren_ix + 1 : close_paren_ix])
    if match is None:
        raise ValueError(f"String does not match expected pattern: {s}")
    num_chars = int(match.group(1))
    num_repeats = int(match.group(2))
    end_ix = close_paren_ix + num_chars
    return s[:open_paren_ix] + s[close_paren_ix + 1 : end_ix + 1] * num_repeats + _decompress(s[end_ix + 1:])


def solve_part_1(puzzle_input: list[str]):
    s = puzzle_input[0]
    return len(_decompress(s))


def solve_part_2(puzzle_input: list[str]):
    s = puzzle_input[0]

    # raises RecursionError: maximum recursion depth exceeded
    while "(" in s:
        s = _decompress(s)
    return len(s)
