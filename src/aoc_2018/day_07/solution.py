"""
Advent of Code 2018
Day 7: The Sum of Its Parts
"""

import copy
from collections import defaultdict

import regex as re

REGEX_PATTERN = re.compile(r"Step (?P<step_one>[A-Z]) must be finished before step (?P<step_two>[A-Z]) can begin")


def parse_input(puzzle_input: list[str]) -> tuple[int, int, set[str], dict[str, set[str]], dict[str, set[str]]]:
    num_workers = int(puzzle_input[0])
    seconds_to_subtract = int(puzzle_input[1])

    all_steps: set[str] = set()
    all_prerequisites: dict[str, set[str]] = defaultdict(set)
    all_dependencies: dict[str, set[str]] = defaultdict(set)

    for line in puzzle_input[2:]:
        match = re.match(REGEX_PATTERN, line)
        assert match is not None
        step_one = match.group("step_one")
        step_two = match.group("step_two")
        all_steps.add(step_one)
        all_steps.add(step_two)
        all_prerequisites[step_two].add(step_one)
        all_dependencies[step_one].add(step_two)

    return num_workers, seconds_to_subtract, all_steps, all_prerequisites, all_dependencies


def _get_available(steps, completed, prerequisites):
    """
    returns a set of steps that have not been completed and have all prerequisites fulfilled
    """
    remaining = steps - completed
    available = {r for r in remaining if prerequisites[r] == set()}
    return available


def _update_prerequisites(prerequisites, dependencies, step):
    """
    prerequisites: dictionary mapping a step to a set of ts prerequisites
    dependencies: dictionary mapping step to a set of steps that depend on it
    step: the step being completed
    returns an updated prerequisite dictionary removing the step being completed
    """
    updated = copy.deepcopy(prerequisites)
    for s in dependencies[step]:
        if step in updated[s]:
            updated[s].remove(step)
    return updated


def solve_part_1(puzzle_input: list[str]):
    """
    returns an order for steps to be completed satisfying all prerequisites as given in day7.txt
    ties are broken alphabetically
    """
    _, _, all_steps, all_prerequisites, all_dependencies = parse_input(puzzle_input)
    steps, prerequisites = copy.deepcopy(all_steps), copy.deepcopy(all_prerequisites)
    completed = set()
    order = []
    while len(completed) < len(steps):
        available = _get_available(steps, completed, prerequisites)
        order.append(min(available))
        completed.add(min(available))
        prerequisites = _update_prerequisites(prerequisites, all_dependencies, min(available))
    return "".join(order)


def _get_required_duration(c, seconds_to_subtract):
    """
    :return: integer duration of time
    >>> get_required_duration('A')
    61
    >>> get_required_duration('Z')
    86
    """
    return ord(c) - 4 - seconds_to_subtract


def _timestep(workers, completed, prerequisites, all_steps, all_dependencies, seconds_to_subtract):
    """
    symbolizes the passage of one step of time
    """
    for w, s in workers.items():
        if s is not None:
            workers[w] = (s[0], s[1] - 1)
            if workers[w][1] == 0:  # completed step
                workers[w] = None
                completed.add(s[0])
                prerequisites = _update_prerequisites(prerequisites, all_dependencies, s[0])
    available_workers = {w for w in workers if not workers[w]}
    being_completed = {workers[w][0] for w in workers if workers[w] is not None}
    available_steps = _get_available(all_steps, completed.union(being_completed), prerequisites)
    while available_workers and available_steps:
        w = min(available_workers)
        s = min(available_steps)
        workers[w] = (s, _get_required_duration(s, seconds_to_subtract))
        available_workers = {w for w in workers if not workers[w]}
        being_completed = {workers[w][0] for w in workers if workers[w] is not None}
        available_steps = _get_available(all_steps, completed.union(being_completed), prerequisites)
    return workers, completed, prerequisites


def solve_part_2(puzzle_input: list[str]):
    """
    returns the amount of time required to complete all the steps
    given durations as described in get_required_duration
    ties are broken alphabetically
    """
    num_workers, seconds_to_subtract, all_steps, all_prerequisites, all_dependencies = parse_input(puzzle_input)
    # maps worker -> None if idle
    # maps worker -> (step, time remaining) otherwise
    workers = dict.fromkeys(range(num_workers))
    completed = set()
    time = 0
    _, prerequisites = copy.deepcopy(all_steps), copy.deepcopy(all_prerequisites)
    while len(completed) < len(all_steps):
        workers, completed, prerequisites = _timestep(
            workers,
            completed,
            prerequisites,
            all_steps,
            all_dependencies,
            seconds_to_subtract,
        )
        time += 1
    return time - 1
