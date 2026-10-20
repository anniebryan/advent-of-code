"""
Advent of Code 2019
Day 4: Secure Container
"""

import regex as re

REGEX_PATTERN = re.compile(r"(?P<min_r>\d+)-(?P<max_r>\d+)")


def parse_input(puzzle_input: list[str]) -> tuple[int, int]:
    match = re.match(REGEX_PATTERN, puzzle_input[0])
    assert match is not None
    min_r = int(match.group("min_r"))
    max_r = int(match.group("max_r"))
    return min_r, max_r


def _adjacent_digits(n):
    s = str(n)
    adjacent = [s[i] == s[i + 1] for i in range(len(s) - 1)]
    return any(adjacent)


def _never_decreases(n):
    s = str(n)
    decreases = [s[i] > s[i + 1] for i in range(len(s) - 1)]
    return not any(decreases)


def _contains_double(n):
    s = str(n)
    lengths = []
    current = 1
    for i in range(len(s) - 1):
        if s[i] == s[i + 1]:
            current += 1
        else:
            lengths.append(current)
            current = 1
    lengths.append(current)
    return 2 in lengths


def solve_part_1(puzzle_input: list[str]):
    min_r, max_r = parse_input(puzzle_input)
    valid_passwords = [n for n in range(min_r, max_r + 1) if _adjacent_digits(n) and _never_decreases(n)]
    return len(valid_passwords)


def solve_part_2(puzzle_input: list[str]):
    min_r, max_r = parse_input(puzzle_input)
    valid_passwords = [n for n in range(min_r, max_r + 1) if _contains_double(n) and _never_decreases(n)]
    return len(valid_passwords)
