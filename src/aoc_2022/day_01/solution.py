"""
Advent of Code 2022
Day 1: Calorie Counting
"""


def parse_input(puzzle_input: list[str]) -> list[list[int]]:
    elves = []
    current_elf = []
    for cal in puzzle_input:
        if cal == "":
            elves.append(current_elf)
            current_elf = []
        else:
            current_elf.append(int(cal))
    elves.append(current_elf)
    return elves


def _get_max_three(a, b, c, current_elf):
    if current_elf > c:
        c = current_elf
        if current_elf > b:
            b, c = current_elf, b
            if current_elf > a:
                a, b = current_elf, a
    return a, b, c


def _max_three_elves(elves):
    a, b, c, current_elf = 0, 0, 0, 0
    for elf in elves:
        a, b, c = _get_max_three(a, b, c, current_elf)
        current_elf = sum(elf)
    return _get_max_three(a, b, c, current_elf)


def solve_part_1(puzzle_input: list[str]):
    elves = parse_input(puzzle_input)
    return _max_three_elves(elves)[0]


def solve_part_2(puzzle_input: list[str]):
    elves = parse_input(puzzle_input)
    return sum(_max_three_elves(elves))
