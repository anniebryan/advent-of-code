"""
Advent of Code 2017
Day 23: Coprocessor Conflagration
"""

from aoc_utils import (
    Instruction,
    JnzInstruction,
    MulInstruction,
    SetInstruction,
    SubInstruction,
)


def _parse_instruction(line: str) -> Instruction:
    parts = line.split()
    cmd = parts[0]
    match cmd:
        case "set":
            return SetInstruction.from_line(line)
        case "sub":
            return SubInstruction.from_line(line)
        case "mul":
            return MulInstruction.from_line(line)
        case "jnz":
            return JnzInstruction.from_line(line)
        case _:
            raise ValueError(f"Unsupported instruction {cmd}")


def parse_input(puzzle_input: list[str]) -> list[Instruction]:
    instructions: list[Instruction] = []
    for line in puzzle_input:
        instructions.append(_parse_instruction(line))
    return instructions


def solve_part_1(puzzle_input: list[str]) -> int:
    instructions = parse_input(puzzle_input)

    registers: dict[str, int] = {}
    num_mul = 0
    prev_i = None
    i = 0

    while True:
        if i >= len(instructions):
            break
        inst = instructions[i]
        if isinstance(inst, MulInstruction):
            num_mul += 1
        prev_i = i
        registers, _, i, _ = inst.execute(registers, i)
        if i == prev_i:
            break
    return num_mul


def _is_composite(n: int) -> bool:
    """Return whether n has a factor other than 1 and itself."""
    for divisor in range(2, int(n ** 0.5) + 1):
        if n % divisor == 0:
            return True
    return False


def solve_part_2(puzzle_input: list[str]) -> int:
    b = 81 * 100 + 100000
    c = b + 17000
    step_size = 17

    return sum(_is_composite(n) for n in range(b, c + 1, step_size))
