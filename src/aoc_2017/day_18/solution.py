"""
Advent of Code 2017
Day 18: Duet
"""

from collections import deque

from aoc_utils import (
    AddInstruction,
    Instruction,
    JgzInstruction,
    ModInstruction,
    MulInstruction,
    RcvInstruction,
    RcvPart2Instruction,
    SetInstruction,
    SndInstruction,
)


def _parse_instruction(line: str, part_2: bool) -> Instruction:
    parts = line.split()
    cmd = parts[0]
    match cmd:
        case "snd":
            return SndInstruction.from_line(line)
        case "set":
            return SetInstruction.from_line(line)
        case "add":
            return AddInstruction.from_line(line)
        case "mul":
            return MulInstruction.from_line(line)
        case "mod":
            return ModInstruction.from_line(line)
        case "rcv":
            if part_2:
                return RcvPart2Instruction.from_line(line)
            else:
                return RcvInstruction.from_line(line)
        case "jgz":
            return JgzInstruction.from_line(line)
        case _:
            raise ValueError(f"Unsupported instruction {cmd}")


def parse_input(puzzle_input: list[str], part_2: bool) -> tuple[bool, list[Instruction]]:
    if part_2:
        skip = puzzle_input[0] == "part 1 only"
    else:
        skip = puzzle_input[0] == "part 2 only"

    instructions: list[Instruction] = []
    for line in puzzle_input[1:]:
        instructions.append(_parse_instruction(line, part_2))

    return skip, instructions


def solve_part_1(puzzle_input: list[str]) -> int:
    skip, instructions = parse_input(puzzle_input, False)
    if skip:
        raise NotImplementedError

    registers: dict[str, int] = {}
    sounds: list[int] = []
    i = 0
    while True:
        inst = instructions[i]
        registers, sound, i, should_return = inst.execute(registers, i)
        if sound is not None:
            sounds.append(sound)
        if should_return:
            break
    return sounds[-1]


def solve_part_2(puzzle_input: list[str]) -> int:
    skip, instructions = parse_input(puzzle_input, True)
    if skip:
        raise NotImplementedError

    registers: dict[int, dict[str, int]] = {0: {"p": 0}, 1: {"p": 1}}
    queues: dict[int, deque] = {0: deque(), 1: deque()}
    indices: dict[int, int] = {0: 0, 1: 0}
    num_sends: dict[int, int] = {0: 0, 1: 0}

    while True:
        made_progress = False

        for prog in range(2):
            i = indices[prog]

            if i < 0 or i >= len(instructions):
                continue

            inst = instructions[i]
            registers[prog], output, indices[prog], is_receiving = inst.execute(registers[prog], i)
            if is_receiving:
                assert isinstance(inst, RcvPart2Instruction)
                queue = queues[prog]
                if queue:
                    registers[prog][inst.x] = queue.popleft()
                    indices[prog] += 1
                    made_progress = True
            else:
                made_progress = True
                if output is not None:
                    queues[1 - prog].append(output)
                    num_sends[prog] += 1

        if not made_progress:
            return num_sends[1]
