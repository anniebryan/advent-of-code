"""
Advent of Code 2018
Day 8: Memory Maneuver
"""

from typing import Generator

import regex as re


def parse_input(puzzle_input: list[str]) -> Generator[int]:
    return (int(d) for d in re.findall(r"\d+", puzzle_input[0]))


def _process_data(data):
    num_children = next(data)
    num_metadata = next(data)
    children = [_process_data(data) for _ in range(num_children)]
    metadata = [next(data) for _ in range(num_metadata)]
    return children, metadata


def _sum_metadata(node) -> int:
    # returns sum of metadata values for all nodes
    children, metadata = node
    return sum(metadata) + sum(_sum_metadata(child) for child in children)


def solve_part_1(puzzle_input: list[str]) -> int:
    data = parse_input(puzzle_input)
    root = _process_data(data)
    return _sum_metadata(root)


def _value(node) -> int:
    # returns value of root node
    children, metadata = node
    if not children:
        return sum(metadata)
    else:
        return sum([_value(children[m - 1]) for m in metadata if m <= len(children)])


def solve_part_2(puzzle_input: list[str]) -> int:
    data = parse_input(puzzle_input)
    root = _process_data(data)
    return _value(root)
