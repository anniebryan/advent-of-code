"""
Advent of Code 2017
Day 25: The Halting Problem
"""

import re
from abc import ABC, abstractmethod
from collections import defaultdict

IN_STATE_REGEX = re.compile(r"In state (?P<state>[A-Z]):")
IF_CURRENT_VAL_REGEX = re.compile(r"If the current value is (?P<val>\d):")
WRITE_VAL_REGEX = re.compile(r"Write the value (?P<val>\d+)")
MOVE_SLOT_REGEX = re.compile(r"Move one slot to the (?P<direction>.*)")
CONTINUE_STATE_REGEX = re.compile(r"Continue with state (?P<state>[A-Z])")


class Instruction(ABC):
    @abstractmethod
    def execute(self, state: str, tape: dict[int, int], ix: int) -> tuple[str, int]:
        pass


class WriteValueInstruction(Instruction):
    def __init__(self, value: int):
        self.value = value

    def execute(self, state: str, tape: dict[int, int], ix: int) -> tuple[str, int]:
        tape[ix] = self.value
        return state, ix


class MoveSlotInstruction(Instruction):
    def __init__(self, direction: str) -> None:
        assert direction in ("left", "right")
        self.direction = direction

    def execute(self, state: str, tape: dict[int, int], ix: int) -> tuple[str, int]:
        new_ix = {"left": ix - 1, "right": ix + 1}[self.direction]
        return state, new_ix



class ContinueStateInstruction(Instruction):
    def __init__(self, state: str) -> None:
        self.state = state

    def execute(self, state: str, tape: dict[int, int], ix: int) -> tuple[str, int]:
        return self.state, ix


class Condition:
    def __init__(self, value: int, instructions_if_true: list[Instruction]):
        self.value = value
        self.instructions_if_true = instructions_if_true

    def eval(self, value: int) -> bool:
        return self.value == value

    def add_instruction(self, instruction: Instruction) -> None:
        self.instructions_if_true.append(instruction)


def _parse_instructions(puzzle_input: list[str]) -> dict[str, list[Condition]]:
    i = 0
    state: str | None = None
    current_cond: Condition | None = None
    instructions: dict[str, list[Condition]] = defaultdict(list)
    while i < len(puzzle_input):
        line = puzzle_input[i].strip()
        if (match := re.match(IN_STATE_REGEX, line)) is not None:
            state = match.group("state")
        elif (match := re.match(IF_CURRENT_VAL_REGEX, line)) is not None:
            val = int(match.group("val"))
            assert val in (0, 1)
            current_cond = Condition(val, [])
            assert state is not None
            instructions[state].append(current_cond)
        elif line == "":
            pass
        else:
            line = line.removeprefix("- ").removesuffix(".")
            assert current_cond is not None
            if (match := re.match(WRITE_VAL_REGEX, line)) is not None:
                val = int(match.group("val"))
                current_cond.add_instruction(WriteValueInstruction(val))
            elif (match := re.match(MOVE_SLOT_REGEX, line)) is not None:
                direction = match.group("direction")
                current_cond.add_instruction(MoveSlotInstruction(direction))
            elif (match := re.match(CONTINUE_STATE_REGEX, line)) is not None:
                cont_state = match.group("state")
                current_cond.add_instruction(ContinueStateInstruction(cont_state))
            else:
                raise ValueError(f"Could not match {line=}")
        i += 1
    return instructions


def _get_steps(instructions_for_state: list[Condition], current_val: int) -> list[Instruction]:
    for cond in instructions_for_state:
        if cond.eval(current_val):
            return cond.instructions_if_true
    raise ValueError("Could not determine instructions")


def parse_input(puzzle_input: list[str]) -> tuple[str, int, dict[str, list[Condition]]]:
    start_state = puzzle_input[0].removeprefix("Begin in state ").removesuffix(".")
    num_steps = int(puzzle_input[1].removeprefix("Perform a diagnostic checksum after ").removesuffix(" steps."))
    instructions = _parse_instructions(puzzle_input[3:])
    return start_state, num_steps, instructions


def solve_part_1(puzzle_input: list[str]) -> int:
    state, num_steps, instructions = parse_input(puzzle_input)
    tape: dict[int, int] = defaultdict(int)
    ix = 0
    for _ in range(num_steps):
        for step in _get_steps(instructions[state], tape[ix]):
            state, ix = step.execute(state, tape, ix)
    return sum(tape.values())


def solve_part_2(puzzle_input: list[str]) -> None:
    return
