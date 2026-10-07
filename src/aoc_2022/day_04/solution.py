"""
Advent of Code 2022
Day 4: Camp Cleanup
"""


def parse_input(puzzle_input: list[str]) -> list[tuple[int, int, int, int]]:
    vals = []
    for r in puzzle_input:
        elf_one, elf_two = r.split(",")
        a, b = elf_one.split("-")
        c, d = elf_two.split("-")
        vals.append((int(a), int(b), int(c), int(d)))
    return vals


def solve_part_1(puzzle_input: list[str]):
    vals = parse_input(puzzle_input)
    num_overlap = 0
    for a, b, c, d in vals:
        if a <= c <= d <= b:
            num_overlap += 1
        elif c <= a <= b <= d:
            num_overlap += 1
    return num_overlap


def solve_part_2(puzzle_input: list[str]):
    vals = parse_input(puzzle_input)
    num_overlap = 0
    for a, b, c, d in vals:
        if a <= c <= b:
            num_overlap += 1
        elif c <= a <= d:
            num_overlap += 1
    return num_overlap
