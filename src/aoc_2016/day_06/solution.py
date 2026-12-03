"""
Advent of Code 2016
Day 6: Signals and Noise
"""

from collections import Counter


def parse_input(puzzle_input: list[str]) -> list[Counter]:
    char_counts = [Counter() for _ in range(len(puzzle_input[0]))]
    for line in puzzle_input:
        for i, char in enumerate(line):
            char_counts[i][char] += 1
    return char_counts


def solve_part_1(puzzle_input: list[str]) -> str:
    char_counts = parse_input(puzzle_input)
    message = []
    for counter in char_counts:
        message.append(counter.most_common(1)[0][0])
    return "".join(message)


def solve_part_2(puzzle_input: list[str]) -> str:
    char_counts = parse_input(puzzle_input)
    message = []
    for counter in char_counts:
        message.append(counter.most_common()[-1][0])
    return "".join(message)
