"""
Advent of Code 2023
Day 19: Aplenty
"""

import re
from enum import Enum, auto
from math import prod

LINE_PATTERN = re.compile(r"(?P<name>.*)\{(?P<rule>.*)\}")
RULE_PATTERN = re.compile(r"(?P<varname>[a-z])(?P<sign>[<>])(?P<threshold>\d+)")

MIN_VALUE = 1
MAX_VALUE = 4_000


class Outcome(Enum):
    ACCEPT = auto()
    REJECT = auto()

    def __repr__(self) -> str:
        if self == Outcome.ACCEPT:
            return "A"
        if self == Outcome.REJECT:
            return "R"
        raise ValueError(f"Invalid Outcome: {self}")


def _parse_outcome(outcome: str) -> "Outcome | Rule | str":
    if "," in outcome:
        return Rule(outcome)
    if outcome == "A":
        return Outcome.ACCEPT
    if outcome == "R":
        return Outcome.REJECT
    return outcome


class Rule:
    def __init__(self, rule: str):
        cond, rest = rule.split(":", 1)
        match = re.match(RULE_PATTERN, cond)
        assert match is not None
        self.varname = match.group("varname")
        self.sign = match.group("sign")
        self.threshold = int(match.group("threshold"))
        self.cond = lambda x: (x > self.threshold) if self.sign == ">" else (x < self.threshold)

        outcome_if_true, outcome_if_false = rest.split(",", 1)
        self.outcome_if_true = _parse_outcome(outcome_if_true)
        self.outcome_if_false = _parse_outcome(outcome_if_false)

    def __repr__(self) -> str:
        return (
            f"Rule({self.varname}{self.sign}{self.threshold}:"
            + f"{repr(self.outcome_if_true)},"
            + f"{repr(self.outcome_if_false)})"
        )

    def execute(self, **kwargs: int) -> str | Outcome:
        """Returns either an outcome (accept/reject) or the name of the next workflow to run."""
        value = kwargs[self.varname]
        outcome = self.outcome_if_true if self.cond(value) else self.outcome_if_false
        if isinstance(outcome, Outcome):
            return outcome
        if isinstance(outcome, Rule):
            return outcome.execute(**kwargs)
        return outcome


def parse_input(puzzle_input: list[str]) -> tuple[dict[str, Rule], list[dict[str, int]]]:
    rules: dict[str, Rule] = {}

    i = 0
    while True:
        line = puzzle_input[i]
        if line == "":
            break
        match = re.match(LINE_PATTERN, line)
        assert match is not None
        workflow_name = match.group("name")
        rules[workflow_name] = Rule(match.group("rule"))
        i += 1

    all_parts: list[dict[str, int]] = []
    for line in puzzle_input[i + 1 :]:
        parts = {}
        for part in line[1:-1].split(","):
            part_name, rating = part.split("=")
            parts[part_name] = int(rating)
        all_parts.append(parts)

    return rules, all_parts


def _part_is_accepted(part: dict[str, int], rules: dict[str, Rule], rule_name: str) -> bool:
    rule = rules[rule_name]
    outcome = rule.execute(**part)
    if outcome == Outcome.ACCEPT:
        return True
    if outcome == Outcome.REJECT:
        return False
    return _part_is_accepted(part, rules, outcome)


def _num_combinations_accepted(
    rules: dict[str, Rule],
    rule: Rule,
    **kwargs: int,
) -> int:
    num_combinations = 0

    min_val = kwargs[f"{rule.varname}_min"]
    max_val = kwargs[f"{rule.varname}_max"]

    if rule.outcome_if_true != Outcome.REJECT:
        if rule.sign == "<":
            new_min_val = min_val
            new_max_val = min(max_val, rule.threshold) - 1
        else:
            new_min_val = max(min_val, rule.threshold) + 1
            new_max_val = max_val
        n = max(new_max_val - new_min_val + 1, 0)
        kwargs[f"{rule.varname}_min"] = new_min_val
        kwargs[f"{rule.varname}_max"] = new_max_val

        if n > 0:
            if rule.outcome_if_true == Outcome.ACCEPT:
                num_combinations += n * prod(
                    max(kwargs[f"{v}_max"] - kwargs[f"{v}_min"] + 1, 0) for v in "xmas" if v != rule.varname
                )
            elif isinstance(rule.outcome_if_true, Rule):
                num_combinations += _num_combinations_accepted(rules, rule.outcome_if_true, **kwargs)
            else:
                num_combinations += _num_combinations_accepted(rules, rules[rule.outcome_if_true], **kwargs)

    if rule.outcome_if_false != Outcome.REJECT:
        if rule.sign == "<":
            new_min_val = max(min_val, rule.threshold)
            new_max_val = max_val
        else:
            new_min_val = min_val
            new_max_val = min(max_val, rule.threshold)
        n = max(new_max_val - new_min_val + 1, 0)
        kwargs[f"{rule.varname}_min"] = new_min_val
        kwargs[f"{rule.varname}_max"] = new_max_val

        if n > 0:
            if rule.outcome_if_false == Outcome.ACCEPT:
                num_combinations += n * prod(
                    max(kwargs[f"{v}_max"] - kwargs[f"{v}_min"] + 1, 0) for v in "xmas" if v != rule.varname
                )
            elif isinstance(rule.outcome_if_false, Rule):
                num_combinations += _num_combinations_accepted(rules, rule.outcome_if_false, **kwargs)
            elif rule.outcome_if_false != Outcome.REJECT:
                num_combinations += _num_combinations_accepted(rules, rules[rule.outcome_if_false], **kwargs)

    return num_combinations


def solve_part_1(puzzle_input: list[str]) -> int:
    rules, all_parts = parse_input(puzzle_input)
    total_rating = 0
    for part in all_parts:
        if _part_is_accepted(part, rules, "in"):
            total_rating += sum(part.values())
    return total_rating


def solve_part_2(puzzle_input: list[str]) -> int:
    rules, _ = parse_input(puzzle_input)
    return _num_combinations_accepted(
        rules, rules["in"],
        x_min=MIN_VALUE, x_max=MAX_VALUE,
        m_min=MIN_VALUE, m_max=MAX_VALUE,
        a_min=MIN_VALUE, a_max=MAX_VALUE,
        s_min=MIN_VALUE, s_max=MAX_VALUE,
    )
