"""
Advent of Code 2022
Day 11: Monkey in the Middle
"""

from functools import reduce

import regex as re


class Monkey:
    def __init__(self, items, operation, value, divisible_by, throw_if_true, throw_if_false):
        self.items = items

        op = {"+": lambda x, y: x + y, "*": lambda x, y: x * y}[operation]
        if re.match(r"\d", value):
            self.operation = lambda old: op(old, int(value))
        else:
            self.operation = lambda old: op(old, old)

        self.divisible_by = divisible_by
        self.throw_if_true = throw_if_true
        self.throw_if_false = throw_if_false

        self.num_times_inspected = 0
        self.memo = {}

    def append_item(self, item):
        self.items.append(item)

    def inspect_all_items(self, part_2, product):
        while self.items:
            item = self.items.pop(0)
            self.num_times_inspected += 1
            if item not in self.memo:
                divide_by = 1 if part_2 else 3
                worry_level = (self.operation(item) // divide_by) % product
                throw_to = self.throw_if_true if worry_level % self.divisible_by == 0 else self.throw_if_false
                self.memo[item] = (throw_to, worry_level)
            yield self.memo[item]


def parse_input(puzzle_input: list[str]) -> dict[int, Monkey]:
    monkeys: dict[int, Monkey] = {}
    for i in range(0, len(puzzle_input), 7):
        items = [int(n) for n in re.findall("Starting items: (.*)", puzzle_input[i + 1])[0].split(", ")]
        operation, value = re.findall(r"Operation: new = old (\*|\+) (.*)", puzzle_input[i + 2])[0]
        divisible_by = int(re.findall(r"Test: divisible by (\d+)", puzzle_input[i + 3])[0])
        throw_if_true = int(re.findall(r"If true: throw to monkey (\d+)", puzzle_input[i + 4])[0])
        throw_if_false = int(re.findall(r"If false: throw to monkey (\d+)", puzzle_input[i + 5])[0])
        monkeys[i // 7] = Monkey(items, operation, value, divisible_by, throw_if_true, throw_if_false)
    return monkeys


def _n_rounds(monkeys, n, part_2):
    product = reduce(lambda x, y: x * y, map(lambda i: monkeys[i].divisible_by, monkeys))

    for _ in range(n):
        for i in sorted(monkeys.keys()):
            monkey = monkeys[i]
            for thrown_to, worry_level in monkey.inspect_all_items(part_2, product):
                monkeys[thrown_to].append_item(worry_level)
    return monkeys


def _monkey_business(monkeys):
    num_inspections = map(lambda i: monkeys[i].num_times_inspected, monkeys)
    most_active = sorted(num_inspections, reverse=True)
    return most_active[0] * most_active[1]


def solve_part_1(puzzle_input: list[str]):
    monkeys = parse_input(puzzle_input)
    monkeys = _n_rounds(monkeys, 20, False)
    return _monkey_business(monkeys)


def solve_part_2(puzzle_input: list[str]):
    monkeys = parse_input(puzzle_input)
    monkeys = _n_rounds(monkeys, 10000, True)
    return _monkey_business(monkeys)
