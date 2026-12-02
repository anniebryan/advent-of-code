"""
Advent of Code 2026
Day 1: Dusty Shed
"""

from collections import Counter
from math import prod


def parse_input(puzzle_input: list[str]) -> Counter[int]:
    return Counter(int(i) for i in puzzle_input)


def solve_part_1(puzzle_input: list[str]) -> int:
    nums = parse_input(puzzle_input)
    most_common = [t[0] for t in nums.most_common(3)]
    return prod(most_common)


def solve_part_2(puzzle_input: list[str]) -> int:
    nums = parse_input(puzzle_input)
    least_common = [t[0] for t in nums.most_common()[-3:]]
    return prod(least_common)
