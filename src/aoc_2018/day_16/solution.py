"""
Advent of Code 2018
Day 16: Chronal Classification
"""

import ast
import copy
from collections import defaultdict
from enum import Enum


class Opcode(Enum):
    ADDR = 0  # add register
    ADDI = 1  # add immediate
    MULR = 2  # multiply register
    MULI = 3  # multiply immediate
    BANR = 4  # bitwise AND register
    BANI = 5  # bitwise AND immediate
    BORR = 6  # bitwise OR register
    BORI = 7  # bitwise OR immediate
    SETR = 8  # set register
    SETI = 9  # set immediate
    GTIR = 10  # greater-than immediate/register
    GTRI = 11  # greater-than register/immediate
    GTRR = 12  # greater-than register/register
    EQIR = 13  # equal immediate/register
    EQRI = 14  # equal register/immediate
    EQRR = 15  # equal register/register

    def execute_instruction(self, a: int, b: int, c: int, registers: dict[int, int]) -> dict[int, int]:
        new_registers = copy.deepcopy(registers)
        match self:
            case Opcode.ADDR:
                new_registers[c] = registers[a] + registers[b]
            case Opcode.ADDI:
                new_registers[c] = registers[a] + b
            case Opcode.MULR:
                new_registers[c] = registers[a] * registers[b]
            case Opcode.MULI:
                new_registers[c] = registers[a] * b
            case Opcode.BANR:
                new_registers[c] = registers[a] & registers[b]
            case Opcode.BANI:
                new_registers[c] = registers[a] & b
            case Opcode.BORR:
                new_registers[c] = registers[a] | registers[b]
            case Opcode.BORI:
                new_registers[c] = registers[a] | b
            case Opcode.SETR:
                new_registers[c] = registers[a]
            case Opcode.SETI:
                new_registers[c] = a
            case Opcode.GTIR:
                new_registers[c] = 1 if a > registers[b] else 0
            case Opcode.GTRI:
                new_registers[c] = 1 if registers[a] > b else 0
            case Opcode.GTRR:
                new_registers[c] = 1 if registers[a] > registers[b] else 0
            case Opcode.EQIR:
                new_registers[c] = 1 if a == registers[b] else 0
            case Opcode.EQRI:
                new_registers[c] = 1 if registers[a] == b else 0
            case Opcode.EQRR:
                new_registers[c] = 1 if registers[a] == registers[b] else 0
        return new_registers


class Sample:
    def __init__(self, before: list[int], instruction: list[int], after: list[int]):
        self.before = before
        self.instruction = instruction
        self.after = after

    def __repr__(self):
        return f"Sample(before={self.before}, instruction={self.instruction}, after={self.after})"

    @classmethod
    def from_lines(cls, lines: list[str]) -> "Sample":
        if len(lines) != 3:
            raise ValueError(f"Expected 3 lines, got {len(lines)}")
        before = ast.literal_eval(lines[0].split(": ")[1])
        instruction = list(map(int, lines[1].split()))
        after = ast.literal_eval(lines[2].split(": ")[1])
        return cls(before, instruction, after)

    def execute_instruction(self, opcode: Opcode) -> list[int]:
        a, b, c = self.instruction[1:]
        registers = {i: val for i, val in enumerate(self.before)}
        registers = opcode.execute_instruction(a, b, c, registers)
        return [registers[i] for i in range(len(self.before))]

    def matching_opcodes(self) -> set[Opcode]:
        matching_opcodes = set()
        for opcode in Opcode:
            expected = self.execute_instruction(opcode)
            if expected == self.after:
                matching_opcodes.add(opcode)
        return matching_opcodes


def parse_input(puzzle_input: list[str], part_2: bool):
    samples: list[Sample] = []
    current_lines: list[str] = []
    for i, line in enumerate(puzzle_input):
        if line == "":
            if len(current_lines) == 3:
                samples.append(Sample.from_lines(current_lines))
                current_lines = []
            else:
                break
        else:
            current_lines.append(line)
    if len(current_lines) == 3:
        samples.append(Sample.from_lines(current_lines))

    test_program = []
    for line in puzzle_input[i + 1:]:
        if line.strip() == "":
            continue
        test_program.append(list(map(int, line.split())))

    return samples, test_program


def _determine_opcodes(samples: list[Sample]) -> dict[int, Opcode]:
    possible_opcodes: dict[int, set[Opcode]] = {i: set(Opcode) for i in range(16)}
    for sample in samples:
        opcode_num = sample.instruction[0]
        matching_opcodes = set()
        for opcode in Opcode:
            expected = sample.execute_instruction(opcode)
            if expected == sample.after:
                matching_opcodes.add(opcode)
        possible_opcodes[opcode_num] &= matching_opcodes

    confirmed_opcodes: dict[int, Opcode] = {}
    while len(confirmed_opcodes) < 16:
        for k, v in possible_opcodes.items():
            if len(v) == 1:
                confirmed_opcodes[k] = v.pop()

        for k in confirmed_opcodes:
            if k in possible_opcodes:
                del possible_opcodes[k]

        for k, v in possible_opcodes.items():
            if k not in confirmed_opcodes:
                v -= set(confirmed_opcodes.values())

    return confirmed_opcodes


def solve_part_1(puzzle_input: list[str]) -> int:
    samples, _ = parse_input(puzzle_input, False)

    num_samples = 0
    for sample in samples:
        if len(sample.matching_opcodes()) >= 3:
            num_samples += 1
    return num_samples


def solve_part_2(puzzle_input: list[str]):
    samples, test_program = parse_input(puzzle_input, True)
    if test_program == []:
        raise NotImplementedError("Not supported for example input")

    confirmed_opcodes: dict[int, Opcode] = _determine_opcodes(samples)

    registers = defaultdict(int)
    for instruction in test_program:
        opcode_num, a, b, c = instruction
        opcode = confirmed_opcodes[opcode_num]
        registers = opcode.execute_instruction(a, b, c, registers)
    return registers[0]
