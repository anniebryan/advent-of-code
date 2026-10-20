"""
Advent of Code 2020
Day 7: Handy Haversacks
"""

from collections import defaultdict, deque

import regex as re

REGEX_PATTERN = re.compile(r"(?P<outer_bag>[A-Za-z ]+) bags contain (?P<inner_bags>.*)")
SHINY_GOLD = "shiny gold"


def parse_input(puzzle_input: list[str]) -> tuple[dict[str, set[str]], dict[str, set[tuple[int, str]]]]:
    """
    returns (containers, containing)
    containers: a dictionary that maps a string to a set of strings with all bags that can contain that string
    containing: a dictionary that maps a string to a set of tuples (n, b) such that the key must contain n bags of type b
    """
    containers: dict[str, set[str]] = defaultdict(set)
    containing: dict[str, set[tuple[int, str]]] = defaultdict(set)

    for rule in puzzle_input:
        match = re.match(REGEX_PATTERN, rule)
        assert match is not None
        outer_bag = match.group("outer_bag")
        inner_bags = match.group("inner_bags")
        for num, inner_bag in re.findall(r"(\d+) ([A-Za-z ]+?) bags?", inner_bags):
            containers[inner_bag].add(outer_bag)
            containing[outer_bag].add((int(num), inner_bag))

    return containers, containing


def _get_all_possible_containers(containers: dict[str, set[str]], color: str) -> set[str]:
    possible = set()
    seen = set()
    queue = deque()
    queue.append(color)
    while queue:
        c = queue.pop()
        for container in containers[c]:
            if container not in seen:  # prevents cycles
                possible.add(container)
                seen.add(container)
                queue.append(container)
    return possible


def _get_total_num_containing(color: str, containing: dict[str, set[tuple[int, str]]]) -> int:
    num_containing = 0
    for t in containing[color]:
        num_containing += t[0] * (1 + _get_total_num_containing(t[1], containing))
    return num_containing


def solve_part_1(puzzle_input: list[str]):
    containers, _ = parse_input(puzzle_input)
    return len(_get_all_possible_containers(containers, SHINY_GOLD))


def solve_part_2(puzzle_input: list[str]):
    _, containing = parse_input(puzzle_input)
    return _get_total_num_containing(SHINY_GOLD, containing)
