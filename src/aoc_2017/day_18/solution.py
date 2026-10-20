"""
Advent of Code 2017
Day 18: Duet
"""

from abc import ABC, abstractmethod
from collections import deque


class Instruction(ABC):

    @abstractmethod
    def execute(
        self,
        registers: dict[str, int],
        i: int,
    ) -> tuple[dict[str, int], int | None, int, bool]:
        pass


class SndInstruction(Instruction):
    def __init__(self, x: str | int):
        self.x = x

    def __repr__(self) -> str:
        return f"Sound instruction with x={self.x}"

    def execute(
        self,
        registers: dict[str, int],
        i: int,
    ) -> tuple[dict[str, int], int | None, int, bool]:
        value = int(registers.get(self.x, 0)) if isinstance(self.x, str) else int(self.x)
        return registers, value, i + 1, False

class SetInstruction(Instruction):
    def __init__(self, x: str, y: str | int):
        self.x = x
        self.y = y

    def __repr__(self) -> str:
        return f"Set instruction with x={self.x}, y={self.y}"

    def execute(
        self,
        registers: dict[str, int],
        i: int,
    ) -> tuple[dict[str, int], int | None, int, bool]:
        registers[self.x] = registers.get(self.y, 0) if isinstance(self.y, str) else int(self.y)
        return registers, None, i + 1, False


class AddInstruction(Instruction):
    def __init__(self, x: str, y: str | int):
        self.x = x
        self.y = y

    def __repr__(self) -> str:
        return f"Add instruction with x={self.x}, y={self.y}"

    def execute(
        self,
        registers: dict[str, int],
        i: int,
    ) -> tuple[dict[str, int], int | None, int, bool]:
        registers[self.x] = registers.get(self.x, 0)
        registers[self.x] += registers.get(self.y, 0) if isinstance(self.y, str) else int(self.y)
        return registers, None, i + 1, False


class MulInstruction(Instruction):
    def __init__(self, x: str, y: str | int):
        self.x = x
        self.y = y

    def __repr__(self) -> str:
        return f"Multiply instruction with x={self.x}, y={self.y}"

    def execute(
        self,
        registers: dict[str, int],
        i: int,
    ) -> tuple[dict[str, int], int | None, int, bool]:
        registers[self.x] = registers.get(self.x, 0)
        registers[self.x] *= registers.get(self.y, 0) if isinstance(self.y, str) else int(self.y)
        return registers, None, i + 1, False


class ModInstruction(Instruction):
    def __init__(self, x: str, y: str | int):
        self.x = x
        self.y = y

    def __repr__(self) -> str:
        return f"Modulo instruction with x={self.x}, y={self.y}"

    def execute(
        self,
        registers: dict[str, int],
        i: int,
    ) -> tuple[dict[str, int], int | None, int, bool]:
        registers[self.x] = registers.get(self.x, 0)
        registers[self.x] %= registers.get(self.y, 0) if isinstance(self.y, str) else int(self.y)
        return registers, None, i + 1, False


class RcvInstruction(Instruction):
    def __init__(self, x: str | int):
        self.x = x

    def __repr__(self) -> str:
        return f"Recover instruction with x={self.x}"

    def execute(
        self,
        registers: dict[str, int],
        i: int,
    ) -> tuple[dict[str, int], int | None, int, bool]:
        val = int(registers.get(self.x, 0)) if isinstance(self.x, str) else int(self.x)
        if val == 0:
            return registers, None, i + 1, False
        return registers, None, i, True


class RcvPart2Instruction(Instruction):
    def __init__(self, x: str):
        self.x = x

    def __repr__(self) -> str:
        return f"Receive instruction with x={self.x}"

    def execute(
        self,
        registers: dict[str, int],
        i: int,
    ) -> tuple[dict[str, int], int | None, int, bool]:
        return registers, None, i, True


class JgzInstruction(Instruction):
    def __init__(self, x: str | int, y: str | int):
        self.x = x
        self.y = y

    def __repr__(self) -> str:
        return f"Jump instruction with x={self.x}, y={self.y}"

    def execute(
        self,
        registers: dict[str, int],
        i: int,
    ) -> tuple[dict[str, int], int | None, int, bool]:
        val = int(registers.get(self.x, 0)) if isinstance(self.x, str) else int(self.x)
        if val <= 0:
            return registers, None, i + 1, False
        offset = int(registers.get(self.y, 0)) if isinstance(self.y, str) else int(self.y)
        return registers, None, i + offset, False


def _is_num(s: str) -> bool: 
    try:
        int(s)
        return True
    except ValueError:
        return False


def _parse_instruction(line: str, part_2: bool) -> Instruction:
    parts = line.split()
    cmd = parts[0]
    match cmd:
        case "snd":
            assert len(parts) == 2
            x = parts[1]
            x = int(x) if _is_num(x) else str(x)
            return SndInstruction(x)
        case "set":
            assert len(parts) == 3
            x = parts[1]
            y = parts[2]
            assert not _is_num(x)
            y = int(y) if _is_num(y) else str(y)
            return SetInstruction(x, y)
        case "add":
            assert len(parts) == 3
            x = parts[1]
            y = parts[2]
            assert not _is_num(x)
            y = int(y) if _is_num(y) else str(y)
            return AddInstruction(x, y)
        case "mul":
            assert len(parts) == 3
            x = parts[1]
            y = parts[2]
            assert not _is_num(x)
            y = int(y) if _is_num(y) else str(y)
            return MulInstruction(x, y)
        case "mod":
            assert len(parts) == 3
            x = parts[1]
            y = parts[2]
            assert not _is_num(x)
            y = int(y) if _is_num(y) else str(y)
            return ModInstruction(x, y)
        case "rcv":
            assert len(parts) == 2
            x = parts[1]
            if part_2:
                assert not _is_num(x)
                return RcvPart2Instruction(x)
            else:
                x = int(x) if _is_num(x) else str(x)
                return RcvInstruction(x)
        case "jgz":
            assert len(parts) == 3
            x = parts[1]
            y = parts[2]
            x = int(x) if _is_num(x) else str(x)
            y = int(y) if _is_num(y) else str(y)
            return JgzInstruction(x, y)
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
