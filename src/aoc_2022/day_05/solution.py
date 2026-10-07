"""
Advent of Code 2022
Day 5: Supply Stacks
"""

from collections import defaultdict

import regex as re


def parse_input(puzzle_input: list[str]) -> tuple[dict[int, list[str]], list[tuple[int, int, int]]]:
    crates = defaultdict(list)
    instructions = []
    is_instruction = False
    for row in puzzle_input:
        if row == "":
            is_instruction = True  # switch
        elif is_instruction:
            items = row.split()
            instructions.append(tuple([int(items[i]) for i in [1, 3, 5]]))
        else:  # crate
            for i, ch in enumerate(row):
                if i % 4 == 1 and ch != " " and not re.match(r"\d+", ch):
                    crates[(i // 4) + 1].append(ch)
    crates = {i: crates[i][::-1] for i in crates}
    return crates, instructions


def _execute_instruction(instruction, crates, part_2):
    a, b, c = instruction
    elems = [crates[b].pop() for _ in range(a)]
    if part_2:
        elems = elems[::-1]
    for elem in elems:
        crates[c].append(elem)
    return crates


def _execute_instructions(crates, instructions, part_2):
    for instruction in instructions:
        crates = _execute_instruction(instruction, crates, part_2)
    return crates


def _topmost_crates(crates):
    topmost = [crates[i][-1] for i in sorted(crates.keys())]
    return "".join(topmost)


def solve_part_1(puzzle_input: list[str]):
    crates, instructions = parse_input(puzzle_input)
    crates = _execute_instructions(crates, instructions, False)
    return _topmost_crates(crates)


def solve_part_2(puzzle_input: list[str]):
    crates, instructions = parse_input(puzzle_input)
    crates = _execute_instructions(crates, instructions, True)
    return _topmost_crates(crates)
