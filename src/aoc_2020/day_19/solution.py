"""
Advent of Code 2020
Day 19: Monster Messages
"""

import regex as re


def parse_input(puzzle_input: list[str]) -> tuple[dict[int, str], list[str]]:
    ix = puzzle_input.index("")
    rules: dict[int, str] = {}
    for rule in puzzle_input[:ix]:
        n, d = rule.split(": ")
        rules[int(n)] = d
    messages = puzzle_input[ix + 1:]
    return rules, messages


def _build_regex(rules: dict[int, str], n: int, part_2: bool) -> str:
    if part_2:
        if n == 8:
            return f"({_build_regex(rules, 42, True)}+)"
        if n == 11:
            return f"(?P<{'r0'}>{_build_regex(rules, 42, True)}(?P>{'r0'})?{_build_regex(rules, 31, True)})"

    rule = rules[n]
    match = re.match(r'"(\w)"', rule)
    if match:
        return match.group(1)

    pattern = []
    for sub_rule in rule.split(" | "):
        pattern.append("".join([_build_regex(rules, int(m), part_2) for m in sub_rule.split()]))
    return f"({'|'.join(pattern)})"


def _solve(puzzle_input: list[str], part_2: bool) -> int:
    rules, messages = parse_input(puzzle_input)
    regex_pattern = re.compile(f"^{_build_regex(rules, 0, part_2)}$")

    num_matches = 0
    for m in messages:
        if re.match(regex_pattern, m):
            num_matches += 1
    return num_matches


def solve_part_1(puzzle_input: list[str]):
    return _solve(puzzle_input, False)


def solve_part_2(puzzle_input: list[str]):
    return _solve(puzzle_input, True)
