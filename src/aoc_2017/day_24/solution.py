"""
Advent of Code 2017
Day 24: Electromagnetic Moat
"""

from collections import defaultdict


def parse_input(puzzle_input: list[str], part_2: bool) -> dict[int, list[int]]:
    components = defaultdict(list)
    for line in puzzle_input:
        start, end = line.split("/")
        start, end = int(start), int(end)
        components[start].append(end)
        components[end].append(start)
    return components


def _options(
        curr_bridge: set[tuple[int, int]],
        curr_port: int,
        all_components: dict[int, list[int]],
) -> list[int]:
    return [
        c for c in all_components.get(curr_port, [])
        if (curr_port, c) not in curr_bridge and (c, curr_port) not in curr_bridge
    ]


def _max_strength(
        all_components: dict[int, list[int]],
        curr_bridge: set[tuple[int, int]] = set(),
        curr_strength: int = 0,
        curr_port: int = 0,
        bridge_length: int | None = None,
) -> int | None:
    strengths = []
    if bridge_length is None or (bridge_length is not None and len(curr_bridge) == bridge_length):
        strengths.append(curr_strength)
    for next_port in _options(curr_bridge, curr_port, all_components):
        s = _max_strength(
            all_components,
            curr_bridge | {(curr_port, next_port)},
            curr_strength + curr_port + next_port,
            next_port,
            bridge_length=bridge_length,
        )
        if s is not None:
            strengths.append(s)
    if strengths:
        return max(strengths)
    return None


def _max_length(
        all_components: dict[int, list[int]],
        curr_bridge: set[tuple[int, int]] = set(),
        curr_port: int = 0,
) -> int:
    lengths = [len(curr_bridge)]
    for next_port in _options(curr_bridge, curr_port, all_components):
        lengths.append(
            _max_length(
                all_components,
                curr_bridge | {(curr_port, next_port)},
                next_port,
            )
        )
    return max(lengths)


def solve_part_1(puzzle_input: list[str]):
    components = parse_input(puzzle_input, False)
    return _max_strength(components)


def solve_part_2(puzzle_input: list[str]):
    components = parse_input(puzzle_input, True)
    max_len = _max_length(components)
    return _max_strength(components, bridge_length=max_len)
