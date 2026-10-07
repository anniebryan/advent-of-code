"""
Advent of Code 2018
Day 2: Inventory Management System
"""

import string


def parse_input(puzzle_input: list[str]) -> list[str]:
    return puzzle_input


def solve_part_1(puzzle_input: list[str]):
    boxes = parse_input(puzzle_input)
    num_2, num_3 = 0, 0
    for box in boxes:
        counts = []
        for letter in string.ascii_lowercase:
            count = box.count(letter)
            counts.append(count)
        if 2 in counts:
            num_2 += 1
        if 3 in counts:
            num_3 += 1
    return num_2 * num_3


def solve_part_2(puzzle_input: list[str]):
    boxes = parse_input(puzzle_input)
    for i, box_1 in enumerate(boxes):
        remaining = puzzle_input[i + 1 :]
        for j, box_2 in enumerate(remaining):
            different = 0
            for k in range(len(box_1) - 1):  # all 27 letters
                if box_1[k] != box_2[k]:
                    different += 1
                    letter = k
            if different == 1:
                return box_1[0:letter] + box_1[letter + 1 :]
