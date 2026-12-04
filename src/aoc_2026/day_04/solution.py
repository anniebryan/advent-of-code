"""
Advent of Code 2026
Day 4: Perilous Pier
"""

from collections import deque
from typing import Iterator


def _repeat(instructions: list[str], length: int) -> str:
    if None in instructions:
        raise ValueError
    inst_str = "".join(instructions) * (length // len(instructions) + 1)
    return inst_str[:length]


def _matches(instructions, barcode):
    q_indices = {i for i, ch in enumerate(barcode) if ch == "?"}
    barcode_without_q_indices = barcode.replace("?", "")
    instructions_without_q_indices = "".join(ch for i, ch in enumerate(instructions) if i not in q_indices)
    return barcode_without_q_indices == instructions_without_q_indices


def _sequences_of_length(unique_chars, length: int) -> Iterator:
    instructions: list[str | None] = [None] * length
    q = deque([instructions])
    while q:
        instructions = q.popleft()
        if None in instructions:
            i = instructions.index(None)
            for color in unique_chars:
                new_instructions = instructions[:]
                new_instructions[i] = color
                q.append(new_instructions)
        else:
            yield instructions
    return


def _min_instructions_required(barcode: str) -> int:
    unique_chars = set(barcode) - {"?"}
    if (length := len(unique_chars)) == 0:
        return 1
    while True:
        for instructions in _sequences_of_length(unique_chars, length):
            repeated_instructions = _repeat(instructions, len(barcode))
            if _matches(repeated_instructions, barcode):
                return len(instructions)
        length += 1    


def solve_part_1(puzzle_input: list[str]) -> int:
    total = 0
    for barcode in puzzle_input:
        total += _min_instructions_required(barcode)
    return total


def solve_part_2(puzzle_input: list[str]) -> int:
    # TODO: part 1 solution does not scale
    barcode = "".join(puzzle_input)
    return _min_instructions_required(barcode)
