"""
Advent of Code 2026
Day 5: Rhythmic Factory
"""

import copy
import re
from abc import ABC, abstractmethod


class Button(ABC):
    @classmethod
    def from_str(cls, s: str, part_2: bool) -> "Button":
        if (match := re.match(r"\[(?P<value>\d+)\]", s)):
            return AppendButton(match.group("value"), part_2)
        if (match := re.match(r"\[\*(?P<value>\d+)\]", s)):
            return MultiplyButton(int(match.group("value")), part_2)
        if (match := re.match(r"\[\/(?P<value>\d+)\]", s)):
            return DivideButton(int(match.group("value")))
        if (match := re.match(r"\[(?P<a>\d)->(?P<b>\d)\]", s)):
            return ReplaceButton(match.group("a"), match.group("b"))
        if s == "[oct]":
            return OctalButton(part_2)
        if s == "[bksp]":
            return BackspaceButton()
        raise NotImplementedError

    @abstractmethod
    def press(self, start_value: int) -> int:
        pass


class AppendButton(Button):
    def __init__(self, value: str, part_2: bool):
        self.value = value
        self.part_2 = part_2

    def __repr__(self) -> str:
        return f"[{self.value}]"

    def press(self, start_value: int) -> int:
        res = int(f"{start_value}{self.value}")
        if self.part_2 and len(str(res)) > 4:
            return start_value
        return res


class MultiplyButton(Button):
    def __init__(self, value: int, part_2: bool):
        self.value = value
        self.part_2 = part_2

    def __repr__(self) -> str:
        return f"[*{self.value}]"

    def press(self, start_value: int) -> int:
        res = start_value * self.value
        if self.part_2 and len(str(res)) > 4:
            return start_value
        return res


class DivideButton(Button):
    def __init__(self, value: int):
        self.value = value

    def __repr__(self) -> str:
        return f"[/{self.value}]"

    def press(self, start_value: int) -> int:
        return start_value // self.value


class ReplaceButton(Button):
    def __init__(self, a: str, b: str):
        self.a = a
        self.b = b

    def __repr__(self) -> str:
        return f"[{self.a}->{self.b}]"

    def press(self, start_value: int) -> int:
        return int(str(start_value).replace(self.a, self.b))


class OctalButton(Button):
    def __init__(self, part_2: bool):
        self.part_2 = part_2

    def __repr__(self) -> str:
        return "[oct]"

    def press(self, start_value: int) -> int:
        res = int(f"{start_value:o}")
        if self.part_2 and len(str(res)) > 4:
            return start_value
        return res


class BackspaceButton(Button):
    def __repr__(self) -> str:
        return "[bksp]"

    def press(self, start_value: int) -> int:
        value_str = str(start_value)
        if len(value_str) == 1:
            return 0
        return int(value_str[:-1])


def _reachable_numbers(
        buttons: list[Button],
        max_presses: int | None,
        numbers_so_far: dict[int, list[Button]],
) -> dict[int, list[Button]]:
    if max_presses == 0:
        return numbers_so_far

    new_numbers_so_far = copy.deepcopy(numbers_so_far)
    found_new_number = False
    for button in buttons:
        for num, buttons_to_num in numbers_so_far.items():
            value = button.press(num)
            if value not in new_numbers_so_far:
                new_numbers_so_far[value] = buttons_to_num + [button]
                found_new_number = True

    if max_presses is not None:
        return _reachable_numbers(buttons, max_presses - 1, new_numbers_so_far)
    if found_new_number:
        return _reachable_numbers(buttons, max_presses, new_numbers_so_far)
    return new_numbers_so_far


def parse_input(puzzle_input: list[str], part_2: bool) -> list[Button]:
    return [Button.from_str(s, part_2) for s in puzzle_input[0].split(" ")]


def solve_part_1(puzzle_input: list[str]):
    buttons = parse_input(puzzle_input, False)
    number_to_buttons = _reachable_numbers(buttons, 3, {0: []})
    return sum(number_to_buttons.keys())


def solve_part_2(puzzle_input: list[str]):
    buttons = parse_input(puzzle_input, True)
    number_to_buttons = _reachable_numbers(buttons, None, {0: []})
    return sum(number_to_buttons.keys())
