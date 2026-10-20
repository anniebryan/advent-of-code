"""
Advent of Code 2017
Day 17: Spinlock
"""

from collections import deque

from aoc_utils import LinkedList

NUM_INSERTIONS_PT_1 = 2017
NUM_INSERTIONS_PT_2 = 50_000_000


def parse_input(puzzle_input: list[str]) -> int:
    return int(puzzle_input[0])


def _solve(puzzle_input: list[str], part_2: bool) -> int:
    num = parse_input(puzzle_input)

    q = deque([0])

    num_insertions = NUM_INSERTIONS_PT_2 if part_2 else NUM_INSERTIONS_PT_1
    for i in range(1, num_insertions + 1):
        q.rotate(-num)
        q.append(i)

    if part_2:
        return q[q.index(0) + 1]
    else:
        return q.popleft()


def solve_part_1(puzzle_input: list[str]):
    return _solve(puzzle_input, False)


def solve_part_2(puzzle_input: list[str]):
    return _solve(puzzle_input, True)
