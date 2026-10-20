"""
Advent of Code 2018
Day 9: Marble Mania
"""

from collections import defaultdict, deque

import regex as re

REGEX_PATTERN = re.compile(r"(?P<num_players>[\d]+) players; last marble is worth (?P<last_marble>[\d]+) points")


def parse_input(puzzle_input: list[str]) -> tuple[int, int]:
    match = re.match(REGEX_PATTERN, puzzle_input[0])
    assert match is not None
    num_players = int(match.group("num_players"))
    last_marble = int(match.group("last_marble"))
    return num_players, last_marble


def _run_game(num_players: int, last_marble: int) -> int:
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


def solve_part_1(puzzle_input: list[str]) -> int:
    num_players, last_marble = parse_input(puzzle_input)
    return _run_game(num_players, last_marble)


def solve_part_2(puzzle_input: list[str]) -> int:
    num_players, last_marble = parse_input(puzzle_input)
    last_marble *= 100
    return _run_game(num_players, last_marble)
