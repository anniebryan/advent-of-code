"""
Advent of Code 2018
Day 12: Subterranean Sustainability
"""


def parse_input(puzzle_input: list[str]) -> set[int]:
    initial_state = puzzle_input[0].split()[-1]
    indices = {i for i in range(len(initial_state)) if initial_state[i] == "#"}
    return indices


def _get_rules(puzzle_input):
    rules = puzzle_input[2:]
    rule_map = {}
    for rule in rules:
        key, _, val = rule.split()
        rule_map[key] = val
    return rule_map


def _time_step(indices, rules):
    new_indices = set()
    for i in range(min(indices) - 1, max(indices) + 2):
        s = []
        for j in range(5):
            if i + j - 2 in indices:
                s.append("#")
            else:
                s.append(".")
        if rules.get("".join(s)) == "#":
            new_indices.add(i)
    return new_indices


def _run_n_generations(puzzle_input, n):
    indices = parse_input(puzzle_input)
    rules = _get_rules(puzzle_input)
    for _ in range(n):
        indices = _time_step(indices, rules)
    return indices


def solve_part_1(puzzle_input: list[str]):
    return sum(_run_n_generations(puzzle_input, 20))


def solve_part_2(puzzle_input: list[str]):
    return sum(_run_n_generations(puzzle_input, 2000)) + (50000000000 - 2000) * 75
