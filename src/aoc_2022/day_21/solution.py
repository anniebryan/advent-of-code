"""
Advent of Code 2022
Day 21: Monkey Math
"""

import operator
from dataclasses import dataclass

from aoc_utils import Expression, Variable

OPS = {
    "+": operator.add,
    "-": operator.sub,
    "*": operator.mul,
    "/": operator.truediv,
}


@dataclass
class Monkey:
    number: Variable | int | None
    monkey_one_name: str | None
    monkey_two_name: str | None
    operation: str | None

    def get_number(self, monkeys: dict[str, "Monkey"]) -> int | Variable | Expression:
        if self.number is not None:
            return self.number

        assert self.monkey_one_name is not None
        monkey_one = monkeys[self.monkey_one_name]

        assert self.monkey_two_name is not None
        monkey_two = monkeys[self.monkey_two_name]

        left_val = monkey_one.get_number(monkeys)
        right_val = monkey_two.get_number(monkeys)

        assert self.operation is not None
        if isinstance(left_val, int) and isinstance(right_val, int):
            return int(OPS[self.operation](left_val, right_val))
        return Expression(left_val, right_val, self.operation)


def parse_input(puzzle_input: list[str]) -> dict[str, Monkey]:
    monkeys = {}

    for row in puzzle_input:
        name, expression = row.split(": ", 1)
        parts = expression.split()

        if len(parts) == 1:
            monkey = Monkey(int(parts[0]), None, None, None)
        else:
            left, operation, right = parts
            monkey = Monkey(None, left, right, operation)

        monkeys[name] = monkey

    return monkeys


def _reverse_operation(operation: str, target: int, known: int, unknown_on_left: bool) -> int:
    match operation:
        case "+":
            return target - known
        case "-":
            return target + known if unknown_on_left else known - target
        case "*":
            return int(target / known)
        case "/":
            return int(target * known) if unknown_on_left else int(known / target)
        case _:
            raise ValueError(f"Unsupported operation: {operation}")


def _set_equal(monkeys: dict[str, Monkey]):
    root_monkey = monkeys["root"]
    monkeys["humn"].number = Variable("X")

    assert root_monkey.monkey_one_name is not None
    monkey_one = monkeys[root_monkey.monkey_one_name]

    assert root_monkey.monkey_two_name is not None
    monkey_two = monkeys[root_monkey.monkey_two_name]

    expression = monkey_one.get_number(monkeys)
    target_value = monkey_two.get_number(monkeys)
    assert isinstance(target_value, int)

    while isinstance(expression, Expression):
        if isinstance(expression.left, int):
            target_value = _reverse_operation(
                expression.op_symbol, target_value, expression.left, unknown_on_left=False
            )
            expression = expression.right
        else:
            assert isinstance(expression.right, int)
            target_value = _reverse_operation(
                expression.op_symbol, target_value, expression.right, unknown_on_left=True
            )
            expression = expression.left

    return target_value


def solve_part_1(puzzle_input: list[str]):
    monkeys = parse_input(puzzle_input)
    return monkeys["root"].get_number(monkeys)


def solve_part_2(puzzle_input: list[str]):
    monkeys = parse_input(puzzle_input)
    return _set_equal(monkeys)
