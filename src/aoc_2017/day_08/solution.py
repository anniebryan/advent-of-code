"""
Advent of Code 2017
Day 8: I Heard You Like Registers
"""


class Register:
    def __init__(self, name: str, value: int):
        self.name = name
        self.value = value

    def apply_delta(self, delta: int) -> None:
        self.value += delta


class Condition:
    def __init__(self, register_name: str, op: str, value: int):
        self.register_name = register_name
        self.op = op
        self.value = value

    def evaluate(self, registers: dict[str, Register]) -> bool:
        register = registers[self.register_name]
        actual_value = register.value

        match self.op:
            case "<":
                return actual_value < self.value
            case ">":
                return actual_value > self.value
            case "<=":
                return actual_value <= self.value
            case ">=":
                return actual_value >= self.value
            case "==":
                return actual_value == self.value
            case "!=":
                return actual_value != self.value
            case _:
                raise ValueError(f"Unsupported operation {self.op}")


class Instruction:
    def __init__(
        self,
        register_name_to_change: str,
        inc_or_dec: str,
        amount: int,
        cond: Condition,
    ):
        if inc_or_dec  not in ["inc", "dec"]:
            raise ValueError(f"Unsupported value of inc_or_dec: {inc_or_dec}")

        self.register_name_to_change = register_name_to_change
        self.delta = amount * {"inc": 1, "dec": -1}[inc_or_dec]
        self.cond = cond


def parse_input(puzzle_input: list[str]) -> tuple[dict[str, Register], list[Instruction]]:
    registers: dict[str, Register] = {}
    instructions: list[Instruction] = []

    for line in puzzle_input:
        parts = line.split()
        assert len(parts) == 7
        register_name_to_change, inc_or_dec, amount, _if, cond_register_name, op, value = parts

        for reg_name in (register_name_to_change, cond_register_name):
            if reg_name not in registers:
                register = Register(reg_name, 0)
                registers[reg_name] = register

        assert inc_or_dec in {"inc", "dec"}
        assert _if == "if"

        cond = Condition(cond_register_name, op, int(value))
        instruction = Instruction(register_name_to_change, inc_or_dec, int(amount), cond)
        instructions.append(instruction)

    return registers, instructions


def _solve(puzzle_input: list[str], part_2: bool) -> int:
    registers, instructions = parse_input(puzzle_input)

    max_vals = [max(r.value for r in registers.values())]
    for i in instructions:
        if i.cond.evaluate(registers):
            registers[i.register_name_to_change].apply_delta(i.delta)
            max_vals.append(max(r.value for r in registers.values()))

    return max(max_vals) if part_2 else max_vals[-1]


def solve_part_1(puzzle_input: list[str]) -> int:
    return _solve(puzzle_input, False)


def solve_part_2(puzzle_input: list[str]) -> int:
    return _solve(puzzle_input, True)
