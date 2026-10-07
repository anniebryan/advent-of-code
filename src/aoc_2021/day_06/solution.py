"""
Advent of Code 2021
Day 6: Lanternfish
"""

from collections import defaultdict


def parse_input(puzzle_input: list[str]) -> dict[int, int]:
    timers = defaultdict(int)
    for val in puzzle_input[0].split(","):
        timers[int(val)] += 1
    return timers


def _simulate_day(timers):
    new_timers = {key - 1: val for key, val in timers.items() if key != 0}
    if 0 in timers:
        new_timers[6] = new_timers[6] + timers[0] if 6 in new_timers else timers[0]
        new_timers[8] = new_timers[8] + timers[0] if 8 in new_timers else timers[0]
    return new_timers


def _simulate_n_days(timers, n):
    for _ in range(n):
        timers = _simulate_day(timers)
    return timers


def solve_part_1(puzzle_input: list[str]):
    timers = parse_input(puzzle_input)
    timers = _simulate_n_days(timers, 80)
    return sum(timers.values())


def solve_part_2(puzzle_input: list[str]):
    timers = parse_input(puzzle_input)
    timers = _simulate_n_days(timers, 256)
    return sum(timers.values())
