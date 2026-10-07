"""
Advent of Code 2022
Day 3: Rucksack Reorganization
"""


def parse_input(puzzle_input: list[str]) -> list[str]:
    return puzzle_input


def _letter_in_common(row):
    n = len(row) // 2
    left = set()
    for i in range(len(row)):
        ch = row[i]
        if i < n:
            left.add(ch)
        elif ch in left:
            return ch


def _letter_in_common_3(a, b, c):
    a_ch = set([ch for ch in a])
    b_ch = set([ch for ch in b])
    for ch in c:
        if ch in a_ch and ch in b_ch:
            return ch


def _priority(ch):
    if 97 <= ord(ch) <= 122:
        return ord(ch) - 96
    return ord(ch) - 38


def solve_part_1(puzzle_input: list[str]):
    rows = parse_input(puzzle_input)
    tot = 0
    for row in rows:
        ch = _letter_in_common(row)
        tot += _priority(ch)
    return tot


def solve_part_2(puzzle_input: list[str]):
    rows = parse_input(puzzle_input)
    tot = 0
    for i in range(0, len(rows), 3):
        ch = _letter_in_common_3(*rows[i : i + 3])
        tot += _priority(ch)
    return tot
