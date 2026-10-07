"""
Advent of Code 2021
Day 14: Extended Polymerization
"""

from collections import defaultdict, deque


def parse_input(puzzle_input: list[str]) -> tuple[str, list[tuple[str, str]]]:
    template = puzzle_input[0].strip()
    rules = []
    for line in puzzle_input[2:]:
        pair, char = line.strip().split(" -> ")
        rules.append((pair, char))
    return template, rules


def _execute_rules(rules, text):
    new_text = deque()
    for rule in rules:
        pair, char = rule
        a_valid = False
        while text:
            while not a_valid:
                (a, a_valid) = text.popleft()
                new_text.append((a, a_valid))

            (b, b_valid) = text.popleft()
            while not b_valid:
                new_text.append((b, b_valid))
                (b, b_valid) = text.popleft()
            if f"{a}{b}" == pair:
                new_text.append((char, False))
            new_text.append((b, b_valid))
            (a, a_valid) = (b, b_valid)
        while new_text:
            text.append(new_text.popleft())
    return text


def _n_steps(rules, text, n):
    for _ in range(n):
        new_text = _execute_rules(rules, text)
        text = deque()
        while new_text:
            char, _ = new_text.popleft()
            text.append((char, True))
    return text


def _difference(text):
    counts = defaultdict(int)
    for s in text:
        counts[s] += 1

    most_common = max(counts, key=counts.get)
    least_common = min(counts, key=counts.get)

    return counts[most_common] - counts[least_common]


def solve_part_1(puzzle_input: list[str]):
    template, rules = parse_input(puzzle_input)
    text = deque()
    for s in template:
        text.append((s, True))
    text = _n_steps(rules, text, 10)
    return _difference(text)


# TODO speedup
def solve_part_2(puzzle_input: list[str]):
    template, rules = parse_input(puzzle_input)
    text = deque()
    for s in template:
        text.append((s, True))
    text = _n_steps(rules, text, 40)
    return _difference(text)
