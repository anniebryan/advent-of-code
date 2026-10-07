"""
Advent of Code 2018
Day 9: Marble Mania
"""

from collections import defaultdict, deque

import regex as re


def parse_input(puzzle_input: list[str]) -> tuple[int, int]:
    pattern = r"([\d]+) players; last marble is worth ([\d]+) points"
    num_players, last_marble = map(lambda x: int(x), re.findall(pattern, puzzle_input[0])[0])
    return num_players, last_marble


def _run_game(num_players, last_marble):
    scores = defaultdict(int)
    circle = deque([0])

    for marble in range(last_marble):
        if (marble + 1) % 23 == 0:
            circle.rotate(7)
            index_to_remove = (marble + 1) % num_players
            scores[index_to_remove] += marble + 1 + circle.pop()
            circle.rotate(-1)
        else:
            circle.rotate(-1)
            circle.append(marble + 1)

    return max(scores.values())


def solve_part_1(puzzle_input: list[str]):
    num_players, last_marble = parse_input(puzzle_input)
    return _run_game(num_players, last_marble)


def solve_part_2(puzzle_input: list[str]):
    num_players, last_marble = parse_input(puzzle_input)
    last_marble *= 100
    return _run_game(num_players, last_marble)
